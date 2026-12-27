"""Vercel Serverless Function: /api/v1

Read-only, versioned public API v1 for Darts (https://darts.surf).

Routes (via rewrites in vercel.json):
  GET /api/v1                      endpoint index
  GET /api/v1/skills               list/search with filters (q, market, role, risk_class, licence, network, limit, offset)
  GET /api/v1/skills/<id>          one skill with credit fields
  GET /api/v1/markets              markets and roles with approved counts
  GET /api/v1/export               bulk export of all approved skill metadata

Every response carries mandatory credit fields (author, licence, source_url)
for each skill so downstream consumers cannot drop attribution. Rate limited
per IP (generous for legitimate use, tight enough to deter bulk scraping).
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

try:
    from api._search import search as _search_skills
    from api import _analytics
except ImportError:
    from _search import search as _search_skills
    import _analytics


def _track(counters: list[str], **kwargs) -> None:
    try:
        _analytics.record(counters, **kwargs)
    except Exception:
        pass

API_VERSION = "v1"
SITE_URL = "https://darts.surf"
REPO_RAW = "https://raw.githubusercontent.com/alphaahad/darts/main"
SKILLS_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "skills"))
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,79}$")
RATE_LIMIT = 120
RATE_WINDOW = 60.0
MAX_LIMIT = 100
DEFAULT_LIMIT = 20

_INDEX_CACHE: list[dict] | None = None
_RATE_LOCK = threading.Lock()
_RATE_BUCKETS: dict[str, tuple[float, float]] = {}

CREDIT_NOTICE = ("Credit is required: keep each skill's author, licence and source URL (the credit fields) "
                 "with any copy or derivative, and follow its licence terms.")


class ApiError(Exception):
    def __init__(self, status: int, message: str):
        super().__init__(message)
        self.status = status
        self.message = message


def _fetch_index() -> list[dict]:
    local = os.path.join(os.path.dirname(__file__), "..", "site", "dist", "search-index.json")
    if os.path.exists(local):
        with open(local, encoding="utf-8") as f:
            data = json.load(f)
    else:
        req = urllib.request.Request(f"{SITE_URL}/search-index.json", headers={"User-Agent": "Darts-API/1.0"})
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read().decode("utf-8"))
    items = data if isinstance(data, list) else data.get("skills", [])
    if not isinstance(items, list):
        raise ValueError("unexpected search index shape")
    return items


def _load_index() -> list[dict]:
    global _INDEX_CACHE
    if _INDEX_CACHE is not None:
        return _INDEX_CACHE
    last: Exception | None = None
    for _ in range(2):
        try:
            _INDEX_CACHE = _fetch_index()
            return _INDEX_CACHE
        except Exception as exc:
            last = exc
    raise ApiError(503, "Registry index temporarily unavailable") from last


def _credit_item(it: dict) -> dict:
    sid = it.get("id")
    return {
        "id": sid,
        "name": it.get("n") or it.get("name") or "",
        "description": it.get("d") or it.get("description") or "",
        "market": it.get("m") or "",
        "market_id": it.get("mi") or "",
        "role": it.get("r") or "",
        "role_id": it.get("ri") or "",
        "risk_class": it.get("k") or "A",
        "author": it.get("a") or "",
        "licence": it.get("l") or "",
        "source_url": it.get("u") or "",
        "content_sha256": it.get("h") or "",
        "network": bool(it.get("nw")),
        "url": f"{SITE_URL}/skills/{sid}/",
        "download": f"{SITE_URL}/downloads/dart-{sid}.zip",
        "credit": {"author": it.get("a") or "", "licence": it.get("l") or "", "source_url": it.get("u") or ""},
    }


def _matches(it: dict, f: dict) -> bool:
    if "market" in f:
        want = f["market"]
        if want not in (str(it.get("m") or "").lower(), str(it.get("mi") or "").lower()):
            return False
    if "role" in f:
        want = f["role"]
        if want not in (str(it.get("r") or "").lower(), str(it.get("ri") or "").lower()):
            return False
    if "risk_class" in f and str(it.get("k") or "A").upper() != f["risk_class"]:
        return False
    if "licence" in f and str(it.get("l") or "").strip().lower() != f["licence"]:
        return False
    if "network" in f and bool(it.get("nw")) != f["network"]:
        return False
    return True


def list_skills(query: dict) -> dict:
    q = (query.get("q") or query.get("query") or "").strip()
    if len(q) > 500:
        raise ApiError(400, "Query too long (max 500 characters)")
    filters: dict = {}
    for key in ("market", "role"):
        if query.get(key):
            filters[key] = str(query[key]).strip().lower()[:120]
    if query.get("risk_class") or query.get("class"):
        risk = str(query.get("risk_class") or query.get("class")).strip().upper()
        if risk not in ("A", "B", "C"):
            raise ApiError(400, "risk_class must be A, B or C")
        filters["risk_class"] = risk
    if query.get("licence"):
        filters["licence"] = str(query["licence"]).strip().lower()[:80]
    if query.get("network") is not None and query.get("network") != "":
        val = str(query["network"]).strip().lower()
        if val not in ("true", "false", "1", "0"):
            raise ApiError(400, "network must be true or false")
        filters["network"] = val in ("true", "1")
    try:
        limit = int(query.get("limit", DEFAULT_LIMIT))
        offset = int(query.get("offset", 0))
    except (TypeError, ValueError):
        raise ApiError(400, "limit and offset must be integers")
    if not 1 <= limit <= MAX_LIMIT:
        raise ApiError(400, f"limit must be between 1 and {MAX_LIMIT}")
    if offset < 0:
        raise ApiError(400, "offset must be 0 or greater")
    items = _load_index()
    ranked = _search_skills(items, q) if q else items
    if filters:
        ranked = [it for it in ranked if _matches(it, filters)]
    page = ranked[offset:offset + limit]
    return {
        "api_version": API_VERSION,
        "credit_notice": CREDIT_NOTICE,
        "total": len(ranked),
        "limit": limit,
        "offset": offset,
        "count": len(page),
        "skills": [_credit_item(it) for it in page],
    }


def _read_local(rel: str) -> str | None:
    path = os.path.join(SKILLS_DIR, *rel.split("/"))
    if os.path.isfile(path):
        try:
            with open(path, encoding="utf-8") as f:
                return f.read()
        except (OSError, UnicodeDecodeError):
            return None
    url = f"{REPO_RAW}/skills/{urllib.parse.quote(rel, safe='/')}"
    req = urllib.request.Request(url, headers={"User-Agent": "Darts-API/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            return r.read().decode("utf-8")
    except (urllib.error.HTTPError, urllib.error.URLError, UnicodeDecodeError):
        return None


def get_skill(skill_id: str) -> dict:
    sid = skill_id.strip().lower()
    if not ID_RE.match(sid):
        raise ApiError(400, "Invalid skill id")
    items = {it.get("id"): it for it in _load_index()}
    if sid not in items:
        raise ApiError(404, f"Skill '{sid}' not found in the approved registry")
    base = _credit_item(items[sid])
    raw = _read_local(f"{sid}/source.json")
    detail: dict = {}
    if raw:
        try:
            rec = json.loads(raw)
            if isinstance(rec, dict) and rec.get("id") == sid:
                detail = {
                    "authors": rec.get("authors") or [],
                    "categories": rec.get("categories") or {},
                    "capabilities": rec.get("capabilities") or {},
                    "source": rec.get("source") or {},
                    "labels": rec.get("labels") or [],
                    "modified": bool(rec.get("modified")),
                    "modified_by_darts": bool(rec.get("modified")),
                    "review": {
                        "status": (rec.get("review") or {}).get("status"),
                        "approved": (rec.get("review") or {}).get("approved"),
                        "next_review_due": (rec.get("review") or {}).get("next_review_due"),
                        "standard_version": (rec.get("review") or {}).get("standard_version"),
                        "checklist_url": f"https://github.com/alphaahad/darts/blob/main/{(rec.get('review') or {}).get('checklist')}" if (rec.get("review") or {}).get("checklist") else None,
                    },
                }
        except (ValueError, TypeError):
            detail = {}
    base.update(detail)
    base["api_version"] = API_VERSION
    base["credit_notice"] = CREDIT_NOTICE
    base["skill_md_url"] = f"{REPO_RAW}/skills/{sid}/SKILL.md"
    return base


def list_markets() -> dict:
    items = _load_index()
    markets: dict[str, dict] = {}
    for it in items:
        mid = it.get("mi") or it.get("m") or "other"
        m = markets.setdefault(mid, {"id": mid, "name": it.get("m") or mid, "count": 0, "roles": {}})
        m["count"] += 1
        rid = it.get("ri") or it.get("r") or "other"
        role = m["roles"].setdefault(rid, {"id": rid, "name": it.get("r") or rid, "count": 0})
        role["count"] += 1
    out = []
    for m in sorted(markets.values(), key=lambda x: (-x["count"], x["id"])):
        roles = sorted(m["roles"].values(), key=lambda x: (-x["count"], x["id"]))
        out.append({"id": m["id"], "name": m["name"], "count": m["count"], "roles": roles})
    return {"api_version": API_VERSION, "total": sum(m["count"] for m in out), "markets": out, "credit_notice": CREDIT_NOTICE}


def export_all() -> dict:
    items = _load_index()
    skills = [_credit_item(it) for it in items]
    return {"api_version": API_VERSION, "credit_notice": CREDIT_NOTICE, "total": len(skills), "skills": skills}


def _client_ip(headers) -> str:
    forwarded = (headers.get("x-forwarded-for") or "").strip()
    if forwarded:
        return forwarded.split(",")[0].strip()[:64] or "unknown"
    real = (headers.get("x-real-ip") or "").strip()
    return real[:64] if real else "unknown"


def _take_token(ip: str) -> int | None:
    now = time.monotonic()
    rate = RATE_LIMIT / RATE_WINDOW
    with _RATE_LOCK:
        if len(_RATE_BUCKETS) > 4096:
            for key, (_tokens, last) in list(_RATE_BUCKETS.items()):
                if last < now - RATE_WINDOW * 2:
                    _RATE_BUCKETS.pop(key, None)
        tokens, last = _RATE_BUCKETS.get(ip, (float(RATE_LIMIT), now))
        tokens = min(float(RATE_LIMIT), tokens + max(0.0, now - last) * rate)
        if tokens < 1.0:
            _RATE_BUCKETS[ip] = (tokens, now)
            return max(1, math.ceil((1.0 - tokens) / rate))
        _RATE_BUCKETS[ip] = (tokens - 1.0, now)
        return None


def route(query: dict) -> dict:
    r = (query.get("route") or "index").strip().lower()
    if r in ("", "index"):
        return {
            "api_version": API_VERSION,
            "name": "Darts API",
            "description": "Read-only public API for safety-reviewed AI skills from darts.surf.",
            "documentation": f"{SITE_URL}/developers/",
            "credit_notice": CREDIT_NOTICE,
            "endpoints": [
                {"method": "GET", "path": "/api/v1/skills", "description": "List or search approved skills (q, market, role, risk_class, licence, network, limit, offset)."},
                {"method": "GET", "path": "/api/v1/skills/{id}", "description": "One approved skill with credit, capabilities and links."},
                {"method": "GET", "path": "/api/v1/markets", "description": "Markets and roles with approved skill counts."},
                {"method": "GET", "path": "/api/v1/export", "description": "Bulk metadata export of all approved skills, with credit fields."},
            ],
        }
    if r == "skills":
        return list_skills(query)
    if r == "skill":
        sid = query.get("id") or ""
        return get_skill(str(sid))
    if r == "markets":
        return list_markets()
    if r == "export":
        return export_all()
    raise ApiError(404, "Unknown API route")


class handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict, extra: dict | None = None) -> None:
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "public, max-age=60") if code == 200 else self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Access-Control-Allow-Origin", "*")
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(raw)

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Max-Age", "86400")
        self.end_headers()

    def do_GET(self) -> None:
        retry = _take_token(_client_ip(self.headers))
        if retry is not None:
            _track(["api:429"])
            self._send(429, {"api_version": API_VERSION, "error": "Rate limit exceeded", "retry_after": retry},
                       {"Retry-After": str(retry)})
            return
        parsed = urllib.parse.urlsplit(self.path)
        query = {k: v[-1] for k, v in urllib.parse.parse_qs(parsed.query, keep_blank_values=True).items()}
        r_name = (query.get("route") or "index").strip().lower()
        try:
            payload = route(query)
            if r_name in ("", "index"):
                _track(["api:index"])
            elif r_name == "skills":
                _track(["api:skills"])
            elif r_name == "skill":
                _track(["api:skill"], skill_api=str(query.get("id") or ""))
            elif r_name == "markets":
                _track(["api:markets"])
            elif r_name == "export":
                _track(["api:export"])
            self._send(200, payload, {"X-Darts-API-Version": API_VERSION, "X-RateLimit-Limit": str(RATE_LIMIT)})
        except ApiError as exc:
            _track(["api:error"])
            self._send(exc.status, {"api_version": API_VERSION, "error": exc.message})
        except Exception:
            _track(["api:error"])
            self._send(500, {"api_version": API_VERSION, "error": "Internal error"})
