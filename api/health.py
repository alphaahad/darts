"""Vercel Serverless Function: /api/health

Small uptime-friendly health check for Darts (status page and uptime monitors).
Returns 200 with a stable JSON shape:
    {"status": "ok", "service": "darts", "version": "...", "standard": "1.2", "time": "..."}
Standard library only.
"""
from __future__ import annotations

import json
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler

SERVICE = "darts"
VERSION = "1.0.0"
STANDARD_VERSION = "1.2"


def health_payload() -> dict:
    return {
        "status": "ok",
        "service": SERVICE,
        "version": VERSION,
        "standard": STANDARD_VERSION,
        "time": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
    }


class handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        self._send(200, health_payload())

    def do_HEAD(self) -> None:
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, HEAD, OPTIONS")
        self.send_header("Access-Control-Max-Age", "86400")
        self.end_headers()
