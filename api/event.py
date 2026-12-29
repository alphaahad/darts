"""Vercel Serverless Function: POST /api/event

Same-origin, cookieless aggregate event ingestion for Darts (https://darts.surf).
Never stores IP addresses, cookies, user IDs, session IDs, or raw search text.
Returns 204 No Content even when analytics storage is not yet configured.
Standard library only.
"""
from __future__ import annotations

import json
import math
import re
import threading
import time
from http.server import BaseHTTPRequestHandler

try:
    from api import _analytics
except ImportError:
    import _analytics

MAX_BODY = 1024
RATE_LIMIT = 120
RATE_WINDOW = 60.0
ALLOWED_ORIGINS = frozenset({
    "https://darts.surf",
    "https://www.darts.surf",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
})

_RATE_LOCK = threading.Lock()
_RATE_BUCKETS: dict[str, tuple[float, float]] = {}


def _client_ip(headers) -> str:
    fwd = (headers.get("x-forwarded-for") or "").strip()
    if fwd:
        return fwd.split(",")[0].strip()[:64] or "unknown"
    real = (headers.get("x-real-ip") or "").strip()
    return real[:64] if real else "unknown"


def _take_token(ip: str) -> bool:
    now = time.monotonic()
    rate = RATE_LIMIT / RATE_WINDOW
    with _RATE_LOCK:
        if len(_RATE_BUCKETS) > 4096:
            for k, (_t, last) in list(_RATE_BUCKETS.items()):
                if last < now - RATE_WINDOW * 2:
                    _RATE_BUCKETS.pop(k, None)
        tokens, last = _RATE_BUCKETS.get(ip, (float(RATE_LIMIT), now))
        tokens = min(float(RATE_LIMIT), tokens + max(0.0, now - last) * rate)
        if tokens < 1.0:
            _RATE_BUCKETS[ip] = (tokens, now)
            return False
        _RATE_BUCKETS[ip] = (tokens - 1.0, now)
        return True


_PREVIEW_ORIGIN_RE = re.compile(r"^https://(?:darts|skilling)(?:-[a-z0-9-]+)?\.vercel\.app$")


def _origin_ok(headers) -> bool:
    origin = (headers.get("origin") or "").strip().rstrip("/")
    if not origin:
        return True
    if origin in ALLOWED_ORIGINS:
        return True
    # Allow only this project's Vercel preview deployments
    return bool(_PREVIEW_ORIGIN_RE.match(origin))


def handle_payload(data: dict) -> bool:
    """Validate and record one cookieless web event payload."""
    ev = str(data.get("event") or "").strip().lower()
    if ev not in _analytics.ALLOWED_WEB_EVENTS:
        return False

    counters = [f"web:{ev}"]
    kwargs: dict = {}

    if ev == "pv":
        raw_path = str(data.get("path") or "/")
        cp = _analytics.clean_path(raw_path)
        kind = _analytics.path_kind(cp)
        counters.append(f"web:pv:{kind}")
        kwargs["path"] = cp
        kwargs["referrer"] = str(data.get("ref") or "")
        if kind == "skill":
            parts = cp.strip("/").split("/")
            if len(parts) >= 2:
                kwargs["skill_view"] = parts[1]
        elif kind == "kit":
            parts = cp.strip("/").split("/")
            if len(parts) >= 2:
                kwargs["kit_view"] = parts[1]
        elif kind == "for":
            parts = cp.strip("/").split("/")
            if len(parts) >= 2:
                kwargs["segment_view"] = parts[1]
    elif ev == "click_result":
        kwargs["skill_click"] = str(data.get("id") or "")
    elif ev == "click_download":
        kwargs["skill_dl"] = str(data.get("id") or "")
    elif ev == "click_kit_download":
        kwargs["kit_dl"] = str(data.get("id") or "")

    return _analytics.record(counters, **kwargs)


class handler(BaseHTTPRequestHandler):
    def _empty(self, code: int) -> None:
        self.send_response(code)
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()

    def do_GET(self) -> None:
        self._empty(405)

    def do_OPTIONS(self) -> None:
        self._empty(204)

    def do_POST(self) -> None:
        # Honor browser Do Not Track / Global Privacy Control strictly
        if self.headers.get("dnt") == "1" or self.headers.get("sec-gpc") == "1":
            self._empty(204)
            return
        if not _origin_ok(self.headers):
            self._empty(403)
            return
        if not _take_token(_client_ip(self.headers)):
            self._empty(429)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except (TypeError, ValueError):
            self._empty(400)
            return
        if length <= 0 or length > MAX_BODY:
            self._empty(400)
            return
        try:
            raw = self.rfile.read(length)
            data = json.loads(raw.decode("utf-8"))
        except Exception:
            self._empty(400)
            return
        if not isinstance(data, dict):
            self._empty(400)
            return
        try:
            handle_payload(data)
        except Exception:
            pass
        self._empty(204)
