"""Unit tests for the public API v1 in api/v1.py."""
from __future__ import annotations

import email.message
import io
import json
import unittest
from unittest import mock

from api import v1

ITEMS = [
    {"id": "pdf", "n": "PDF Toolkit", "d": "Work with pdf documents.", "m": "Productivity", "r": "General",
     "mi": "productivity", "ri": "general", "k": "A", "l": "MIT", "a": "Alice", "u": "https://github.com/a/b",
     "h": "a" * 64, "nw": False},
    {"id": "budget-helper", "n": "Budget Helper", "d": "Track a household budget.", "m": "Finance",
     "r": "Personal Finance", "mi": "finance", "ri": "personal-finance", "k": "C", "l": "Apache-2.0",
     "a": "Bob", "u": "https://github.com/c/d", "h": "b" * 64, "nw": True},
]


def _handler(path: str):
    h = object.__new__(v1.handler)
    h.path = path
    h.rfile = io.BytesIO(b"")
    h.wfile = io.BytesIO()
    h.headers = email.message.Message()
    h.headers["x-real-ip"] = "198.51.100.7"
    h.status = None
    h.send_response = lambda code, message=None: setattr(h, "status", code)
    h.send_header = lambda key, value: None
    h.end_headers = lambda: None
    return h


class ApiV1Test(unittest.TestCase):
    def setUp(self) -> None:
        v1._RATE_BUCKETS.clear()
        patcher = mock.patch.object(v1, "_load_index", return_value=list(ITEMS))
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_list_skills_has_credit_fields(self) -> None:
        res = v1.route({"route": "skills", "risk_class": "a"})
        self.assertEqual(res["api_version"], "v1")
        self.assertEqual(res["total"], 1)
        s = res["skills"][0]
        self.assertEqual(s["id"], "pdf")
        self.assertEqual(s["credit"], {"author": "Alice", "licence": "MIT", "source_url": "https://github.com/a/b"})
        self.assertIn("credit_notice", res)

    def test_structured_filters(self) -> None:
        res = v1.route({"route": "skills", "market": "finance", "network": "true", "licence": "apache-2.0"})
        self.assertEqual([s["id"] for s in res["skills"]], ["budget-helper"])
        res = v1.route({"route": "skills", "network": "false"})
        self.assertEqual([s["id"] for s in res["skills"]], ["pdf"])

    def test_bad_parameters_are_400(self) -> None:
        for q in ({"risk_class": "Z"}, {"network": "maybe"}, {"limit": "0"}, {"limit": "101"}, {"offset": "-1"}):
            with self.subTest(q=q), self.assertRaises(v1.ApiError) as ctx:
                v1.route({"route": "skills", **q})
            self.assertEqual(ctx.exception.status, 400)

    def test_get_skill_and_missing(self) -> None:
        rec = {"id": "pdf", "authors": [{"name": "Alice"}], "license": "MIT", "risk_class": "A",
               "capabilities": {"network": []}, "review": {"status": "approved", "approved": "2026-12-01"}}
        with mock.patch.object(v1, "_read_local", return_value=json.dumps(rec)):
            res = v1.route({"route": "skill", "id": "pdf"})
        self.assertEqual(res["risk_class"], "A")
        self.assertEqual(res["review"]["status"], "approved")
        with self.assertRaises(v1.ApiError) as ctx:
            v1.route({"route": "skill", "id": "missing-skill"})
        self.assertEqual(ctx.exception.status, 404)

    def test_markets_and_export(self) -> None:
        mk = v1.route({"route": "markets"})
        self.assertEqual(mk["total"], 2)
        self.assertEqual({m["id"] for m in mk["markets"]}, {"productivity", "finance"})
        ex = v1.route({"route": "export"})
        self.assertEqual(ex["total"], 2)
        self.assertTrue(all("credit" in s for s in ex["skills"]))

    def test_handler_get(self) -> None:
        h = _handler("/api/v1?route=skills&q=budget")
        h.do_GET()
        self.assertEqual(h.status, 200)
        payload = json.loads(h.wfile.getvalue())
        self.assertEqual(payload["skills"][0]["id"], "budget-helper")
        h = _handler("/api/v1?route=skill&id=nope")
        h.do_GET()
        self.assertEqual(h.status, 404)


if __name__ == "__main__":
    unittest.main()
