"""Behavioral tests for api/recommend.py (opt-in AI search rerank)."""
from __future__ import annotations

import http.client
import json
import os
import threading
import unittest
from http.server import ThreadingHTTPServer
from unittest import mock

from api import recommend


class _FakeResp:
    def __init__(self, payload: dict):
        self._raw = json.dumps(payload).encode("utf-8")

    def read(self) -> bytes:
        return self._raw

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class _QuietHandler(recommend.handler):
    def log_message(self, format, *args):
        pass


class RecommendTests(unittest.TestCase):
    def setUp(self):
        recommend._RATE_BUCKETS.clear()
        self.srv = ThreadingHTTPServer(("127.0.0.1", 0), _QuietHandler)
        self.addCleanup(self.srv.server_close)
        self.port = self.srv.server_address[1]
        self.t = threading.Thread(target=self.srv.serve_forever, daemon=True)
        self.t.start()
        self.addCleanup(self.srv.shutdown)

    def _post(self, body: dict, headers: dict | None = None):
        hdrs = {"Content-Type": "application/json", "Origin": "https://darts.surf"}
        if headers:
            hdrs.update(headers)
        conn = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        try:
            conn.request("POST", "/api/recommend", body=json.dumps(body).encode("utf-8"), headers=hdrs)
            resp = conn.getresponse()
            raw = resp.read().decode("utf-8")
            return resp.status, json.loads(raw)
        finally:
            conn.close()

    def test_dnt_and_gpc_short_circuit_without_calling_gemini(self):
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "test-key"}), \
             mock.patch("urllib.request.urlopen") as m_open:
            st1, b1 = self._post({"query": "budget plan tool", "candidates": [{"id": "pdf"}]}, {"DNT": "1"})
            st2, b2 = self._post({"query": "budget plan tool", "candidates": [{"id": "pdf"}]}, {"Sec-GPC": "1"})
            self.assertEqual(st1, 200)
            self.assertEqual(b1, {"ok": False, "reason": "dnt_opt_out"})
            self.assertEqual(st2, 200)
            self.assertEqual(b2, {"ok": False, "reason": "dnt_opt_out"})
            m_open.assert_not_called()

    def test_origin_guard_rejects_foreign_vercel_app_and_allows_project_preview(self):
        st_bad, b_bad = self._post(
            {"query": "budget plan tool", "candidates": [{"id": "pdf"}]},
            {"Origin": "https://evil-app.vercel.app"},
        )
        self.assertEqual(st_bad, 403)
        self.assertEqual(b_bad["reason"], "origin_not_allowed")

        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": ""}):
            st_ok, b_ok = self._post(
                {"query": "budget plan tool", "candidates": [{"id": "pdf"}]},
                {"Origin": "https://darts-git-main.vercel.app"},
            )
            # Passed origin check and hit missing API key check
            self.assertEqual(st_ok, 503)
            self.assertEqual(b_ok["reason"], "no_api_key")

    def test_valid_request_filters_hallucinated_ids_and_respects_env_model(self):
        fake_gemini = {
            "candidates": [{
                "content": {
                    "parts": [{
                        "text": json.dumps({
                            "recommendations": [
                                {"id": "pdf", "reason": "Handles PDF files."},
                                {"id": "hallucinated-id", "reason": "Should be dropped."},
                            ]
                        })
                    }]
                }
            }]
        }
        seen_urls = []

        def fake_urlopen(req, timeout=7):
            seen_urls.append(req.full_url)
            return _FakeResp(fake_gemini)

        import contextlib, io
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "test-key", "GEMINI_MODEL": "gemini-custom-test"}), \
             mock.patch("urllib.request.urlopen", side_effect=fake_urlopen), \
             contextlib.redirect_stdout(io.StringIO()):
            st, body = self._post({
                "query": "merge and extract pdf pages",
                "candidates": [{"id": "pdf", "n": "PDF toolkit", "d": "Work with PDFs"}],
            })
            self.assertEqual(st, 200)
            self.assertTrue(body["ok"])
            self.assertEqual(body["recommendations"], [{"id": "pdf", "reason": "Handles PDF files."}])
            self.assertEqual(len(seen_urls), 1)
            self.assertIn("models/gemini-custom-test:generateContent", seen_urls[0])


if __name__ == "__main__":
    unittest.main()
