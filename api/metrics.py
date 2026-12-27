"""Vercel Serverless Function: GET /api/metrics?days=7|30

Read-only public aggregate metrics endpoint for Darts (/stats/).
Exposes ONLY anonymous daily counters, conversion funnels, and top IDs/domains.
Never exposes IPs, cookies, user IDs, or raw search queries.
Standard library only.
"""
from __future__ import annotations

import json
import urllib.parse
from http.server import BaseHTTPRequestHandler

try:
    from api import _analytics
except ImportError:
    import _analytics


class handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        qs = urllib.parse.parse_qs(urllib.parse.urlsplit(self.path).query)
        try:
            days = int((qs.get("days") or ["7"])[-1])
        except ValueError:
            days = 7
        days = 30 if days >= 30 else 7
        try:
            payload = _analytics.fetch_summary(days=days)
            code = 200
        except Exception:
            payload = {"enabled": False, "days": days, "reason": "Metrics temporarily unavailable."}
            code = 200
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "public, max-age=60, s-maxage=60")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)
