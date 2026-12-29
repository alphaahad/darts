"""Vercel Serverless Function: /api/recommend

Uses GEMINI_API_KEY (configured on Vercel) to rerank pre-filtered Darts
candidates for natural-language use-case queries and explain why each fits.
Falls back cleanly across multiple Gemini models on quota/rate-limit or 5xx.
Only the Darts site (and local preview) may call it, with a per-IP token bucket.
Standard library only.
"""
from __future__ import annotations

import json
import math
import os
import re
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler

MAX_BODY = 32768
DEFAULT_MODELS = (
    "gemini-2.5-flash",
    "gemini-2.5-flash-lite",
)

ALLOWED_ORIGINS = frozenset({
    "https://darts.surf",
    "https://www.darts.surf",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
})
_PREVIEW_ORIGIN_RE = re.compile(r"^https://(?:darts|skilling)(?:-[a-z0-9-]+)?\.vercel\.app$")
RATE_LIMIT = 20
RATE_WINDOW = 60.0

_RATE_LOCK = threading.Lock()
_RATE_BUCKETS: dict[str, tuple[float, float]] = {}


def _configured_models() -> tuple[str, ...]:
    env_model = os.environ.get("GEMINI_MODEL", "").strip()
    if env_model:
        out = [env_model]
        for m in DEFAULT_MODELS:
            if m != env_model:
                out.append(m)
        return tuple(out[:2])
    return DEFAULT_MODELS


def _is_dnt(headers) -> bool:
    return (
        (headers.get("DNT") or "").strip() == "1"
        or (headers.get("Sec-GPC") or "").strip() == "1"
    )


def _match_origin(origin: str) -> bool:
    return origin in ALLOWED_ORIGINS or bool(_PREVIEW_ORIGIN_RE.match(origin))


def _origin_allowed(headers) -> bool:
    origin = (headers.get("Origin") or "").strip().rstrip("/")
    if origin and _match_origin(origin):
        return True
    referer = (headers.get("Referer") or "").strip()
    if referer:
        try:
            parts = urllib.parse.urlsplit(referer)
        except ValueError:  # malformed URL
            return False
        if _match_origin(f"{parts.scheme}://{parts.netloc}"):
            return True
    return False


def _client_ip(headers) -> str:
    forwarded = (headers.get("x-forwarded-for") or "").strip()
    if forwarded:
        return forwarded.split(",")[0].strip()[:64] or "unknown"
    real = (headers.get("x-real-ip") or "").strip()
    if real:
        return real[:64]
    return "unknown"


def _take_token(ip: str, capacity: int | None = None, window: float | None = None) -> int | None:
    """Consume one token; return Retry-After seconds when the bucket is empty."""
    capacity = RATE_LIMIT if capacity is None else capacity
    window = RATE_WINDOW if window is None else window
    rate = capacity / window
    now = time.monotonic()
    with _RATE_LOCK:
        if len(_RATE_BUCKETS) > 4096:
            for key, (_tokens, last) in list(_RATE_BUCKETS.items()):
                if last < now - window * 2:
                    _RATE_BUCKETS.pop(key, None)
        tokens, last = _RATE_BUCKETS.get(ip, (float(capacity), now))
        tokens = min(float(capacity), tokens + max(0.0, now - last) * rate)
        if tokens < 1.0:
            _RATE_BUCKETS[ip] = (tokens, now)
            return max(1, math.ceil((1.0 - tokens) / rate))
        _RATE_BUCKETS[ip] = (tokens - 1.0, now)
        return None


class handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict, extra_headers: dict | None = None) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        for key, value in (extra_headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(raw)

    def do_POST(self) -> None:
        if _is_dnt(self.headers):
            self._send(200, {"ok": False, "reason": "dnt_opt_out"})
            return

        if not _origin_allowed(self.headers):
            self._send(403, {"ok": False, "reason": "origin_not_allowed"})
            return

        retry_after = _take_token(_client_ip(self.headers))
        if retry_after is not None:
            self._send(
                429,
                {"ok": False, "reason": "rate_limited"},
                {"Retry-After": str(retry_after)},
            )
            return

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
        if not isinstance(body, dict):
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
        for model in _configured_models():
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
