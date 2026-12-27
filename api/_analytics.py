"""Cookieless aggregate analytics & funnel helper for Darts (stdlib only).

Uses Upstash Redis REST API (free tier) when configured via:
  - UPSTASH_REDIS_REST_URL + UPSTASH_REDIS_REST_TOKEN (preferred)
  - KV_REST_API_URL + KV_REST_API_TOKEN (Vercel KV / Marketplace fallback)

Privacy guarantees enforced in code:
  - Never stores IP addresses, cookies, user IDs, session IDs, User-Agent strings,
    or raw free-text search queries.
  - Only increments allow-listed daily aggregate counters, normalized path buckets,
    domain-only referrers, public approved skill/kit/segment IDs, and MCP client names.
  - Every daily key expires after 90 days (TTL) to stay comfortably within free storage.
  - Gracefully becomes a fast no-op when Redis env vars are not configured.
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

TTL_SECONDS = 90 * 24 * 3600  # 90 days
TIMEOUT_S = 1.4
MAX_DIM_LEN = 80

SKILL_ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,79}$")
PATH_RE = re.compile(r"^/[a-z0-9/_-]{0,78}$")
DOMAIN_RE = re.compile(r"^[a-z0-9.-]{1,64}$")
CLIENT_RE = re.compile(r"[^A-Za-z0-9 ._-]")

ALLOWED_WEB_EVENTS = frozenset({
    "pv",
    "search",
    "search_zero",
    "search_ai",
    "click_result",
    "click_download",
    "click_kit_download",
    "click_copy",
    "click_copy_mcp",
    "click_outbound_bmc",
    "click_outbound_github",
    "click_outbound_linkedin",
    "click_outbound_mail",
})

ALLOWED_COUNTERS = frozenset({
    *(f"web:{e}" for e in ALLOWED_WEB_EVENTS),
    "web:pv:home",
    "web:pv:skill",
    "web:pv:market",
    "web:pv:kit",
    "web:pv:client",
    "web:pv:for",
    "web:pv:search",
    "web:pv:other",
    "mcp:init",
    "mcp:tools_list",
    "mcp:find_dart",
    "mcp:find_zero",
    "mcp:get_dart",
    "mcp:list_fields",
    "mcp:resources_list",
    "mcp:resources_read",
    "mcp:error",
    "mcp:429",
    "api:index",
    "api:skills",
    "api:skill",
    "api:markets",
    "api:export",
    "api:429",
    "api:error",
})


def _creds() -> tuple[str, str] | None:
    url = (os.environ.get("UPSTASH_REDIS_REST_URL") or os.environ.get("KV_REST_API_URL") or "").strip().rstrip("/")
    tok = (os.environ.get("UPSTASH_REDIS_REST_TOKEN") or os.environ.get("KV_REST_API_TOKEN") or "").strip()
    if not url or not tok or not url.startswith("https://"):
        return None
    return url, tok


def is_enabled() -> bool:
    return _creds() is not None


def _today_utc() -> str:
    return _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%d")


def _recent_days(days: int) -> list[str]:
    today = _dt.datetime.now(_dt.timezone.utc).date()
    return [(today - _dt.timedelta(days=i)).isoformat() for i in range(days - 1, -1, -1)]


def _pipeline(commands: list[list], timeout: float = TIMEOUT_S) -> list | None:
    if not commands:
        return []
    creds = _creds()
    if not creds:
        return None
    url, tok = creds
    req = urllib.request.Request(
        f"{url}/pipeline",
        data=json.dumps(commands).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": f"Bearer {tok}",
            "Content-Type": "application/json",
            "User-Agent": "Darts-Analytics/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = json.loads(r.read().decode("utf-8"))
        return body if isinstance(body, list) else None
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, OSError):
        return None


def _hincr(cmds: list[list], seen_keys: set[str], key: str, field: str, n: int = 1) -> None:
    cmds.append(["HINCRBY", key, field, int(n)])
    if key not in seen_keys:
        cmds.append(["EXPIRE", key, TTL_SECONDS])
        seen_keys.add(key)


def clean_path(raw: str | None) -> str:
    if not raw or not isinstance(raw, str):
        return "/"
    path = urllib.parse.urlsplit(raw).path.lower().strip()
    if not path:
        return "/"
    if not path.startswith("/"):
        path = "/" + path
    path = re.sub(r"/{2,}", "/", path)
    if path != "/" and not path.endswith("/"):
        path += "/"
    if len(path) > 79 or not PATH_RE.match(path):
        return "/other/"
    return path


def path_kind(path: str) -> str:
    if path == "/":
        return "home"
    if path.startswith("/skills/"):
        return "skill"
    if path.startswith("/markets/"):
        return "market"
    if path.startswith("/kits/"):
        return "kit"
    if path.startswith("/clients/"):
        return "client"
    if path.startswith("/for/"):
        return "for"
    if path.startswith("/search/"):
        return "search"
    return "other"


def clean_referrer(raw: str | None) -> str:
    if not raw or not isinstance(raw, str):
        return "direct"
    host = urllib.parse.urlsplit(raw).netloc.lower().strip()
    if ":" in host:
        host = host.split(":", 1)[0]
    if host.startswith("www."):
        host = host[4:]
    if not host or not DOMAIN_RE.match(host):
        return "direct"
    if host == "darts.surf":
        return "internal"
    return host[:64]


def clean_skill_id(raw: str | None) -> str | None:
    if not raw or not isinstance(raw, str):
        return None
    sid = raw.strip().lower()
    return sid if SKILL_ID_RE.match(sid) else None


def clean_client(raw: str | None) -> str | None:
    if not raw or not isinstance(raw, str):
        return None
    s = CLIENT_RE.sub("", raw.strip())[:48].strip().lower()
    return s or None


def record(
    counters: list[str],
    *,
    path: str | None = None,
    referrer: str | None = None,
    skill_dl: str | None = None,
    skill_view: str | None = None,
    skill_mcp: str | None = None,
    skill_api: str | None = None,
    skill_click: str | None = None,
    kit_view: str | None = None,
    kit_dl: str | None = None,
    segment_view: str | None = None,
    mcp_client: str | None = None,
) -> bool:
    """Send one batched aggregate increment to Redis (silent no-op if unconfigured)."""
    if not is_enabled():
        return False
    day = _today_utc()
    cmds: list[list] = []
    seen: set[str] = set()
    day_key = f"d:day:{day}"

    for c in counters:
        if c in ALLOWED_COUNTERS:
            _hincr(cmds, seen, day_key, c)

    if path is not None:
        cp = clean_path(path)
        _hincr(cmds, seen, f"d:pages:{day}", cp)
    if referrer is not None:
        cr = clean_referrer(referrer)
        if cr != "internal":
            _hincr(cmds, seen, f"d:ref:{day}", cr)

    for prefix, val in (
        ("view:", skill_view),
        ("dl:", skill_dl),
        ("mcp:", skill_mcp),
        ("api:", skill_api),
        ("click:", skill_click),
    ):
        sid = clean_skill_id(val)
        if sid:
            _hincr(cmds, seen, f"d:skills:{day}", prefix + sid)

    kv = clean_skill_id(kit_view)
    if kv:
        _hincr(cmds, seen, f"d:kits:{day}", f"view:{kv}")
    kd = clean_skill_id(kit_dl)
    if kd:
        _hincr(cmds, seen, f"d:kits:{day}", f"dl:{kd}")

    sv = clean_skill_id(segment_view)
    if sv:
        _hincr(cmds, seen, f"d:segments:{day}", f"view:{sv}")

    mc = clean_client(mcp_client)
    if mc:
        _hincr(cmds, seen, f"d:clients:{day}", mc)

    if not cmds:
        return False
    return _pipeline(cmds) is not None


def _hash_to_dict(result) -> dict[str, int]:
    """Convert Upstash HGETALL response (flat list or dict) to {field: int}."""
    if isinstance(result, dict):
        return {str(k): int(v) for k, v in result.items() if _is_int(v)}
    if isinstance(result, list):
        out: dict[str, int] = {}
        for i in range(0, len(result) - 1, 2):
            if _is_int(result[i + 1]):
                out[str(result[i])] = int(result[i + 1])
        return out
    return {}


def _is_int(val) -> bool:
    try:
        int(val)
        return True
    except (TypeError, ValueError):
        return False


def _merge(dst: dict[str, int], src: dict[str, int]) -> None:
    for k, v in src.items():
        dst[k] = dst.get(k, 0) + v


def _top_n(counts: dict[str, int], prefix: str = "", limit: int = 10) -> list[dict]:
    items = []
    for k, v in counts.items():
        if prefix and not k.startswith(prefix):
            continue
        label = k[len(prefix):] if prefix else k
        items.append({"key": label, "count": v})
    items.sort(key=lambda x: (-x["count"], x["key"]))
    return items[:limit]


def _pct(num: int, den: int) -> float:
    return round((num / den) * 100.0, 1) if den > 0 else 0.0


def fetch_summary(days: int = 7) -> dict:
    days = 30 if days >= 30 else 7
    if not is_enabled():
        return {
            "enabled": False,
            "days": days,
            "reason": "Connect Upstash Redis (UPSTASH_REDIS_REST_URL and UPSTASH_REDIS_REST_TOKEN) to activate live aggregate counts.",
        }

    day_list = _recent_days(days)
    cmds: list[list] = []
    for d in day_list:
        for ns in ("day", "pages", "ref", "skills", "kits", "segments", "clients"):
            cmds.append(["HGETALL", f"d:{ns}:{d}"])

    res = _pipeline(cmds, timeout=4.0)
    if res is None:
        return {"enabled": False, "days": days, "reason": "Analytics storage temporarily unavailable."}

    totals: dict[str, int] = {}
    pages: dict[str, int] = {}
    refs: dict[str, int] = {}
    skills: dict[str, int] = {}
    kits: dict[str, int] = {}
    segments: dict[str, int] = {}
    clients: dict[str, int] = {}
    daily: list[dict] = []

    stride = 7
    for idx, d in enumerate(day_list):
        base = idx * stride
        def _at(off: int) -> dict[str, int]:
            pos = base + off
            if pos >= len(res) or not isinstance(res[pos], dict):
                return {}
            return _hash_to_dict(res[pos].get("result"))

        day_map = _at(0)
        _merge(totals, day_map)
        _merge(pages, _at(1))
        _merge(refs, _at(2))
        _merge(skills, _at(3))
        _merge(kits, _at(4))
        _merge(segments, _at(5))
        _merge(clients, _at(6))

        mcp_sum = sum(day_map.get(k, 0) for k in ("mcp:init", "mcp:find_dart", "mcp:get_dart", "mcp:list_fields", "mcp:resources_read"))
        api_sum = sum(day_map.get(k, 0) for k in ("api:index", "api:skills", "api:skill", "api:markets", "api:export"))
        dl_sum = day_map.get("web:click_download", 0) + day_map.get("web:click_kit_download", 0)
        daily.append({
            "date": d,
            "web_pv": day_map.get("web:pv", 0),
            "searches": day_map.get("web:search", 0),
            "downloads": dl_sum,
            "mcp_calls": mcp_sum,
            "api_calls": api_sum,
        })

    pv = totals.get("web:pv", 0)
    searches = totals.get("web:search", 0)
    skill_views = totals.get("web:pv:skill", 0)
    actions = (
        totals.get("web:click_download", 0)
        + totals.get("web:click_copy", 0)
        + totals.get("web:click_copy_mcp", 0)
    )
    kit_views = totals.get("web:pv:kit", 0)
    kit_dls = totals.get("web:click_kit_download", 0)
    mcp_init = totals.get("mcp:init", 0)
    mcp_find = totals.get("mcp:find_dart", 0)
    mcp_get = totals.get("mcp:get_dart", 0)
    mcp_zero = totals.get("mcp:find_zero", 0)
    mcp_total = sum(totals.get(k, 0) for k in ("mcp:init", "mcp:tools_list", "mcp:find_dart", "mcp:get_dart", "mcp:list_fields", "mcp:resources_list", "mcp:resources_read"))
    api_total = sum(totals.get(k, 0) for k in ("api:index", "api:skills", "api:skill", "api:markets", "api:export"))

    return {
        "enabled": True,
        "days": days,
        "updated_at": _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "privacy": "Cookieless daily aggregates only. No cookies, no IPs, no user IDs, no raw search text.",
        "kpis": {
            "pageviews": pv,
            "searches": searches,
            "skill_views": skill_views,
            "downloads": totals.get("web:click_download", 0) + kit_dls,
            "copies": totals.get("web:click_copy", 0) + totals.get("web:click_copy_mcp", 0),
            "mcp_calls": mcp_total,
            "api_calls": api_total,
            "outbound_bmc": totals.get("web:click_outbound_bmc", 0),
        },
        "funnels": {
            "web": [
                {"step": "Pageviews", "count": pv, "pct": 100.0 if pv else 0.0},
                {"step": "Searches", "count": searches, "pct": _pct(searches, pv)},
                {"step": "Skill pages", "count": skill_views, "pct": _pct(skill_views, pv)},
                {"step": "Zip / copy actions", "count": actions, "pct": _pct(actions, max(skill_views, 1)) if skill_views else 0.0},
            ],
            "mcp": [
                {"step": "Initialize", "count": mcp_init, "pct": 100.0 if mcp_init else 0.0},
                {"step": "find_dart", "count": mcp_find, "pct": _pct(mcp_find, max(mcp_init, mcp_find))},
                {"step": "get_dart", "count": mcp_get, "pct": _pct(mcp_get, max(mcp_find, 1)) if mcp_find else 0.0},
            ],
            "kits": [
                {"step": "Kit pages", "count": kit_views, "pct": 100.0 if kit_views else 0.0},
                {"step": "Kit zip downloads", "count": kit_dls, "pct": _pct(kit_dls, kit_views)},
            ],
            "mcp_zero_rate_pct": _pct(mcp_zero, mcp_find),
            "search_zero_rate_pct": _pct(totals.get("web:search_zero", 0), searches),
        },
        "totals": totals,
        "daily": daily,
        "top_pages": _top_n(pages, "", 10),
        "top_referrers": _top_n(refs, "", 10),
        "top_skills_viewed": _top_n(skills, "view:", 10),
        "top_skills_downloaded": _top_n(skills, "dl:", 10),
        "top_skills_mcp": _top_n(skills, "mcp:", 10),
        "top_skills_api": _top_n(skills, "api:", 10),
        "top_kits_viewed": _top_n(kits, "view:", 10),
        "top_kits_downloaded": _top_n(kits, "dl:", 10),
        "top_segments": _top_n(segments, "view:", 10),
        "top_mcp_clients": _top_n(clients, "", 10),
    }
