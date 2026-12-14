"""Vercel Serverless Function: /api/recommend

Uses GEMINI_API_KEY (configured on Vercel) to rerank pre-filtered Darts
candidates for natural-language use-case queries and explain why each fits.
Falls back cleanly across multiple Gemini models on quota/rate-limit or 5xx.
Standard library only.
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler

MAX_BODY = 32768
MODELS = (
    "gemini-3.8-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-3.1-flash-lite",
    "gemini-2.5-flash",
)


class handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self) -> None:
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            self._send(503, {"ok": False, "reason": "no_api_key"})
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._send(400, {"ok": False, "reason": "bad_length"})
            return
        if length <= 0 or length > MAX_BODY:
            self._send(413 if length > MAX_BODY else 400, {"ok": False, "reason": "invalid_size"})
            return

        try:
            body = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            self._send(400, {"ok": False, "reason": "invalid_json"})
            return

        query = str(body.get("query") or "").strip()[:240]
        raw_cands = body.get("candidates")
        if not query or not isinstance(raw_cands, list) or not raw_cands:
            self._send(400, {"ok": False, "reason": "missing_query_or_candidates"})
            return

        candidates = []
        valid_ids = set()
        for c in raw_cands[:35]:
            if not isinstance(c, dict) or not c.get("id"):
                continue
            cid = str(c["id"])[:80]
            valid_ids.add(cid)
            candidates.append({
                "id": cid,
                "name": str(c.get("n") or "")[:100],
                "desc": str(c.get("d") or "")[:200],
                "field": f"{c.get('m', '')} / {c.get('r', '')}"[:80],
                "keywords": str(c.get("kw") or "")[:140],
            })

        prompt = (
            "You are a precision skill recommender for Darts (verified AI assistant skills).\n"
            f"User request: {query}\n\n"
            "Pick 3 to 5 best matching skills ONLY from the candidates JSON below. "
            "For each match, write a concise 1-sentence reason explaining how it fits the user's request.\n"
            'Return strictly JSON: {"recommendations":[{"id":"...","reason":"..."}]}\n\n'
            f"Candidates:\n{json.dumps(candidates, ensure_ascii=False)}"
        )

        req_data = json.dumps({
            "contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {
                "responseMimeType": "application/json",
                "temperature": 0.2,
                "maxOutputTokens": 400,
            },
        }).encode("utf-8")

        t0 = time.monotonic()
        last_err = "upstream_error"
        for model in MODELS:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
            req = urllib.request.Request(
                url, data=req_data, headers={"Content-Type": "application/json"}, method="POST"
            )
            try:
                with urllib.request.urlopen(req, timeout=7) as resp:
                    res_json = json.loads(resp.read().decode("utf-8"))
                text = res_json["candidates"][0]["content"]["parts"][0]["text"]
                parsed = json.loads(text)
                recs = [
                    {"id": str(r["id"]), "reason": str(r.get("reason") or "")[:180]}
                    for r in (parsed.get("recommendations") or [])
                    if isinstance(r, dict) and r.get("id") in valid_ids
                ][:5]
                print(json.dumps({
                    "event": "ai_search",
                    "outcome": "ok",
                    "model": model,
                    "results": len(recs),
                    "query_len": len(query),
                    "latency_ms": round((time.monotonic() - t0) * 1000),
                }), flush=True)
                self._send(200, {"ok": True, "model": model, "recommendations": recs})
                return
            except urllib.error.HTTPError as e:
                last_err = f"http_{e.code}"
                if e.code in (400, 401, 403):
                    # Bad key or invalid request: don't burn remaining models
                    break
                continue
            except (urllib.error.URLError, KeyError, IndexError, json.JSONDecodeError, TimeoutError):
                last_err = "model_failed"
                continue

        print(json.dumps({
            "event": "ai_search",
            "outcome": "error",
            "reason": last_err,
            "query_len": len(query),
            "latency_ms": round((time.monotonic() - t0) * 1000),
        }), flush=True)
        self._send(502, {"ok": False, "reason": last_err})
