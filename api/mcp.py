"""Vercel Serverless Function: /api/mcp

Remote Streamable HTTP MCP server (JSON-RPC 2.0) for Darts (https://darts.surf).
Exposes find_dart, get_dart and list_fields as tools, plus MCP resources for
every approved skill (its SKILL.md and any other text file it ships with).
find_dart supports free-text queries and structured filters (market, role,
risk class, licence, network capability). Only aggregate client name+version
is logged, never per-user identity.
Stateless: no SSE stream, no session state. Standard library only.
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

try:  # running from the repo root (tests, local preview)
    from api._search import search as _search_skills
    from api import _analytics
except ImportError:  # Vercel may put api/ itself on sys.path
    from _search import search as _search_skills
    import _analytics


def _track(counters: list[str], **kwargs) -> None:
    try:
        _analytics.record(counters, **kwargs)
    except Exception:
        pass

MAX_BODY = 32768
MAX_QUERY = 500
MAX_RESOURCE_BYTES = 100 * 1024
PROTOCOL_VERSION = "2025-06-18"
SUPPORTED_PROTOCOL_VERSIONS = ("2025-06-18", "2025-03-26", "2024-11-05")
SERVER_INFO = {"name": "darts-mcp", "version": "3.0.0"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,79}$")
REPO_RAW = "https://raw.githubusercontent.com/alphaahad/darts/main"
SKILLS_DIR = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "skills"))

RATE_LIMIT = 60
RATE_WINDOW = 60.0

_INDEX_CACHE: list[dict] | None = None

_RATE_LOCK = threading.Lock()
_RATE_BUCKETS: dict[str, tuple[float, float]] = {}

_RESOURCE_MIME = {
    ".md": "text/markdown",
    ".markdown": "text/markdown",
    ".txt": "text/plain",
    ".json": "application/json",
    ".jsonl": "application/json",
    ".yaml": "application/yaml",
    ".yml": "application/yaml",
    ".py": "text/x-python",
    ".js": "text/javascript",
    ".mjs": "text/javascript",
    ".cjs": "text/javascript",
    ".ts": "text/typescript",
    ".tsx": "text/typescript",
    ".jsx": "text/javascript",
    ".html": "text/html",
    ".htm": "text/html",
    ".css": "text/css",
    ".sh": "text/x-shellscript",
    ".bash": "text/x-shellscript",
    ".ps1": "text/plain",
    ".toml": "application/toml",
    ".ini": "text/plain",
    ".cfg": "text/plain",
    ".csv": "text/csv",
    ".tsv": "text/tab-separated-values",
    ".xml": "application/xml",
    ".sql": "application/sql",
    ".rb": "text/x-ruby",
    ".go": "text/x-go",
    ".rs": "text/x-rust",
    ".java": "text/x-java",
    ".c": "text/x-c",
    ".h": "text/x-c",
    ".cpp": "text/x-c++",
    ".hpp": "text/x-c++",
    ".env": "text/plain",
}
_TEXT_BASENAMES = {
    "LICENSE", "LICENCE", "NOTICE", "COPYING", "AUTHORS", "CHANGELOG",
    "CHANGES", "README", "SKILL", "CONTRIBUTING",
}


class IndexUnavailable(RuntimeError):
    """The search index could not be loaded after a retry."""


class RpcError(Exception):
    """A JSON-RPC error with an explicit code."""

    def __init__(self, code: int, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


# --------------------------------------------------------------------------- index

def _fetch_index() -> list[dict]:
    local_path = os.path.join(os.path.dirname(__file__), "..", "site", "dist", "search-index.json")
    if os.path.exists(local_path):
        with open(local_path, encoding="utf-8") as f:
            data = json.load(f)
    else:
        req = urllib.request.Request(
            "https://darts.surf/search-index.json", headers={"User-Agent": "Darts-MCP/1.0"}
        )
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
    for _attempt in range(2):  # one retry
        try:
            _INDEX_CACHE = _fetch_index()
            return _INDEX_CACHE
        except Exception as exc:  # network, JSON or shape problems
            last = exc
    raise IndexUnavailable("Darts index temporarily unavailable") from last


# --------------------------------------------------------------------------- skills

def _read_skill_file(skill_id: str, filename: str) -> str | None:
    """Read a skill file from the local checkout, else from GitHub raw."""
    local_path = os.path.join(SKILLS_DIR, skill_id, *filename.split("/"))
    if os.path.isfile(local_path):
        try:
            with open(local_path, encoding="utf-8") as f:
                return f.read()
        except (UnicodeDecodeError, OSError):
            return None
    url = f"{REPO_RAW}/skills/{skill_id}/{urllib.parse.quote(filename, safe='/')}"
    req = urllib.request.Request(url, headers={"User-Agent": "Darts-MCP/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            return r.read().decode("utf-8")
    except (urllib.error.HTTPError, urllib.error.URLError, UnicodeDecodeError):
        return None


def _github_entries(skill_id: str, rel: str) -> list | None:
    url = f"https://api.github.com/repos/alphaahad/darts/contents/skills/{skill_id}"
    if rel:
        url += "/" + urllib.parse.quote(rel, safe="/")
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Darts-MCP/1.0", "Accept": "application/vnd.github+json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            data = json.loads(r.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, ValueError):
        return None
    return data if isinstance(data, list) else None


def _skill_manifest(skill_id: str) -> list[str]:
    """Relative paths of the files in a skill folder (source.json excluded)."""
    root = os.path.join(SKILLS_DIR, skill_id)
    if os.path.isdir(root):
        files = []
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames.sort()
            for name in sorted(filenames):
                rel = os.path.relpath(os.path.join(dirpath, name), root).replace(os.sep, "/")
                if rel != "source.json":
                    files.append(rel)
        return sorted(files)

    # Remote fallback: walk the GitHub contents API, bounded.
    files: list[str] = []
    pending = [""]
    prefix = f"skills/{skill_id}/"
    while pending and len(files) < 200 and len(pending) < 20:
        rel_dir = pending.pop()
        entries = _github_entries(skill_id, rel_dir)
        if entries is None:
            break
        for entry in entries:
            if not isinstance(entry, dict):
                continue
            path = str(entry.get("path") or "")
            if not path.startswith(prefix):
                continue
            sub = path[len(prefix):]
            if entry.get("type") == "dir":
                pending.append(sub)
            elif entry.get("type") == "file" and sub != "source.json":
                files.append(sub)
    return sorted(files)


def _resource_mime(rel: str) -> str | None:
    base = rel.rsplit("/", 1)[-1]
    ext = os.path.splitext(base)[1].lower()
    if ext in _RESOURCE_MIME:
        return _RESOURCE_MIME[ext]
    if not ext and base.upper() in _TEXT_BASENAMES:
        return "text/plain"
    return None


def _resolve_resource(skill_id: str, rel: str) -> tuple[str, str]:
    """Validate a resource path and return (normalised relative path, local path)."""
    rel = urllib.parse.unquote(rel).replace("\\", "/")
    if not rel or "\x00" in rel or rel.startswith("/") or re.match(r"^[A-Za-z]:", rel):
        raise RpcError(-32602, "Invalid resource path.")
    parts = rel.split("/")
    if any(p in ("", ".", "..") for p in parts):
        raise RpcError(-32602, "Invalid resource path.")
    root = os.path.realpath(os.path.join(SKILLS_DIR, skill_id))
    target = os.path.realpath(os.path.join(root, *parts))
    try:
        inside = os.path.commonpath([root, target]) == root
    except ValueError:  # different drives on Windows
        inside = False
    if not inside or target == root:
        raise RpcError(-32602, "Invalid resource path.")
    return "/".join(parts), target


# --------------------------------------------------------------------------- tools

def _text_error(message: str) -> dict:
    return {"isError": True, "content": [{"type": "text", "text": message}]}


_CLIENT_TOKEN_RE = re.compile(r"[^A-Za-z0-9 ._@/+:-]")


def _log_client_info(params: dict) -> None:
    """Log aggregate client name+version only (no IP, no identity)."""
    info = params.get("clientInfo")
    if not isinstance(info, dict):
        return
    name = _CLIENT_TOKEN_RE.sub("", str(info.get("name") or ""))[:64].strip()
    version = _CLIENT_TOKEN_RE.sub("", str(info.get("version") or ""))[:32].strip()
    if not name:
        return
    print(json.dumps({"event": "mcp_client_info", "client": name, "version": version}), flush=True)


def _match(item: dict) -> dict:
    sid = item.get("id")
    return {
        "id": sid,
        "name": item.get("n") or item.get("name"),
        "description": item.get("d") or item.get("description"),
        "field": f"{item.get('m', '')} / {item.get('r', '')}".strip(" /"),
        "risk_class": item.get("k") or item.get("c") or item.get("risk_class") or "A",
        "licence": item.get("l") or "",
        "author": item.get("a") or "",
        "source_url": item.get("u") or "",
        "url": f"https://darts.surf/skills/{sid}/",
    }


def _matches_filters(item: dict, filters: dict) -> bool:
    if "market" in filters:
        want = filters["market"].lower()
        if want not in (str(item.get("m") or "").lower(), str(item.get("mi") or "").lower()):
            return False
    if "role" in filters:
        want = filters["role"].lower()
        if want not in (str(item.get("r") or "").lower(), str(item.get("ri") or "").lower()):
            return False
    if "risk_class" in filters:
        if str(item.get("k") or "A").upper() != filters["risk_class"]:
            return False
    if "licence" in filters:
        if str(item.get("l") or "").strip().lower() != filters["licence"]:
            return False
    if "network" in filters:
        if bool(item.get("nw")) != filters["network"]:
            return False
    return True


def _parse_filters(args: dict) -> tuple[dict | None, str | None]:
    filters: dict = {}
    for key in ("market", "role", "licence"):
        if key in args and args[key] is not None:
            value = args[key]
            if not isinstance(value, str):
                return None, f"Invalid '{key}': must be a string."
            value = value.strip()
            if len(value) > 120:
                return None, f"Invalid '{key}': too long (max 120 characters)."
            if value:
                filters[key] = value.lower()
    risk = args.get("risk_class", args.get("class"))
    if risk is not None:
        if not isinstance(risk, str) or risk.strip().upper() not in ("A", "B", "C"):
            return None, "Invalid 'risk_class': must be one of A, B, C."
        filters["risk_class"] = risk.strip().upper()
    if args.get("network") is not None:
        if not isinstance(args["network"], bool):
            return None, "Invalid 'network': must be true or false."
        filters["network"] = args["network"]
    return filters, None


def _tool_find_dart(args: dict) -> dict:
    query = args.get("query")
    if query is not None and not isinstance(query, str):
        return _text_error("Invalid 'query': must be a string.")
    query = (query or "").strip()[:MAX_QUERY]

    filters, problem = _parse_filters(args)
    if problem:
        return _text_error(problem)
    if not query and not filters:
        return _text_error("Missing required 'query' string (or give at least one filter: market, role, risk_class, licence, network).")

    limit = args.get("limit", 5)
    if isinstance(limit, bool) or not isinstance(limit, int) or not 1 <= limit <= 10:
        return _text_error("Invalid 'limit': must be an integer between 1 and 10.")

    items = _load_index()
    ranked = _search_skills(items, query) if query else items
    if filters:
        ranked = [item for item in ranked if _matches_filters(item, filters)]
    matches = [_match(item) for item in ranked[:limit]]
    if not matches:
        _track(["mcp:find_zero"])
    return {"content": [{"type": "text", "text": json.dumps({"matches": matches}, indent=2)}]}


def _tool_get_dart(args: dict) -> dict:
    skill_id = args.get("id")
    if not isinstance(skill_id, str):
        return _text_error("Invalid skill id.")
    skill_id = skill_id.strip().lower()
    if not ID_RE.match(skill_id):
        return _text_error("Invalid skill id.")

    approved_ids = {it.get("id") for it in _load_index()}
    if skill_id not in approved_ids:
        return _text_error(f"Skill '{skill_id}' not found in approved registry.")

    skill_md = _read_skill_file(skill_id, "SKILL.md")
    if not skill_md:
        return _text_error(f"Could not load SKILL.md for '{skill_id}'.")

    src_raw = _read_skill_file(skill_id, "source.json")
    try:
        meta = json.loads(src_raw) if src_raw else {}
    except json.JSONDecodeError:
        meta = {}
    if not isinstance(meta, dict):
        meta = {}
    risk = meta.get("risk_class", "A")
    note = ""
    if risk in ("B", "C"):
        note = (
            f"\n\n[DARTS SAFETY NOTICE: Class {risk} skill - may reference local scripts or network domains. "
            "Review commands/URLs and confirm with the user before executing.]\n"
        )
    licence = meta.get("licence") or meta.get("license") or "See source"
    header = (
        f"# {meta.get('name', skill_id)} ({skill_id})\n"
        f"Risk Class: {risk} | Licence: {licence} | "
        f"URL: https://darts.surf/skills/{skill_id}/{note}\n\n"
    )

    manifest = _skill_manifest(skill_id)
    if manifest:
        listing = "\n".join(f"- {path}" for path in manifest)
    else:
        listing = "(file manifest unavailable from this deployment)"
    footer = (
        f"\n\n## Files in this skill\n{listing}\n\n"
        f"Download as zip: https://darts.surf/downloads/dart-{skill_id}.zip"
    )
    return {"content": [{"type": "text", "text": header + skill_md + footer}]}


def _tool_list_fields(_args: dict) -> dict:
    counts: dict[str, int] = {}
    items = _load_index()
    for it in items:
        m = str(it.get("m") or "other")
        counts[m] = counts.get(m, 0) + 1
    fields = [{"field": k, "count": v} for k, v in sorted(counts.items(), key=lambda x: -x[1])]
    return {"content": [{"type": "text", "text": json.dumps({"total": len(items), "fields": fields}, indent=2)}]}


# --------------------------------------------------------------------------- resources

def _resources_list() -> list[dict]:
    resources = []
    for item in _load_index():
        sid = item.get("id")
        if not isinstance(sid, str) or not ID_RE.match(sid):
            continue
        resources.append({
            "uri": f"darts://skills/{sid}/SKILL.md",
            "name": f"{item.get('n') or item.get('name') or sid} (SKILL.md)",
            "mimeType": "text/markdown",
        })
    return resources


def _tool_read_resource(params: dict) -> dict:
    uri = params.get("uri")
    if not isinstance(uri, str):
        raise RpcError(-32602, "Invalid params: 'uri' must be a string.")
    prefix = "darts://skills/"
    if not uri.startswith(prefix):
        raise RpcError(-32602, "Invalid resource uri: expected darts://skills/<id>/<path>.")
    skill_id, sep, rel = uri[len(prefix):].partition("/")
    if not sep or not rel or not ID_RE.match(skill_id):
        raise RpcError(-32602, "Invalid resource uri: expected darts://skills/<id>/<path>.")

    rel, target = _resolve_resource(skill_id, rel)
    mime = _resource_mime(rel)
    if not mime:
        raise RpcError(-32602, "Unsupported resource type: only text files can be read.")

    local_root = os.path.join(SKILLS_DIR, skill_id)
    if os.path.isdir(local_root) and not os.path.isfile(target):
        raise RpcError(-32002, "Resource not found.")
    if os.path.exists(target):
        if not os.path.isfile(target):
            raise RpcError(-32602, "Resource is not a file.")
        if os.path.getsize(target) > MAX_RESOURCE_BYTES:
            raise RpcError(-32602, "Resource is too large (limit 100 KB).")

    text = _read_skill_file(skill_id, rel)
    if text is None:
        raise RpcError(-32002, "Resource not found.")
    if len(text.encode("utf-8")) > MAX_RESOURCE_BYTES:
        raise RpcError(-32602, "Resource is too large (limit 100 KB).")
    return {"contents": [{"uri": uri, "mimeType": mime, "text": text}]}


TOOLS = [
    {
        "name": "find_dart",
        "description": "Search Darts' safety-reviewed AI skills by natural-language task or keyword, optionally filtered by market, role, risk class, licence or network access.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Task description or keywords (e.g. 'sprint reports from jira'), max 500 characters. Optional when a filter is given."},
                "market": {"type": "string", "description": "Filter by market name or id (e.g. 'Software Engineering' or 'engineering')."},
                "role": {"type": "string", "description": "Filter by role name or id (e.g. 'Code Review & Quality')."},
                "risk_class": {"type": "string", "enum": ["A", "B", "C"], "description": "Filter by risk class: A instructions only, B runs local code, C goes online."},
                "licence": {"type": "string", "description": "Filter by licence (case-insensitive, e.g. 'MIT')."},
                "network": {"type": "boolean", "description": "true: only skills declared to use network; false: only skills declared to use none."},
                "limit": {"type": "integer", "description": "Max results (1-10, default 5)."},
            },
        },
    },
    {
        "name": "get_dart",
        "description": "Fetch the pinned, safety-reviewed SKILL.md instructions, file manifest and zip URL for an approved Darts skill by id.",
        "inputSchema": {
            "type": "object",
            "properties": {"id": {"type": "string", "description": "Skill id from find_dart (e.g. 'write-spec')."}},
            "required": ["id"],
        },
    },
    {
        "name": "list_fields",
        "description": "List every field in Darts with its approved skill count.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]

_TOOL_HANDLERS = {
    "find_dart": _tool_find_dart,
    "get_dart": _tool_get_dart,
    "list_fields": _tool_list_fields,
}


# --------------------------------------------------------------------------- rate limit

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


# --------------------------------------------------------------------------- HTTP

class handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict, extra_headers: dict | None = None) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Access-Control-Allow-Origin", "*")
        for key, value in (extra_headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(raw)

    def _send_empty(self, code: int) -> None:
        self.send_response(code)
        self.send_header("Access-Control-Allow-Origin", "*")
        if code != 204:
            self.send_header("Content-Length", "0")
        self.end_headers()

    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Mcp-Session-Id, MCP-Protocol-Version")
        self.send_header("Access-Control-Max-Age", "86400")
        self.end_headers()

    def do_GET(self) -> None:
        # No SSE stream here: this is a stateless JSON-only Streamable HTTP endpoint.
        self._send(
            405,
            {"error": "Method Not Allowed", "hint": "POST JSON-RPC requests to /api/mcp."},
            {"Allow": "POST"},
        )

    def do_POST(self) -> None:
        retry_after = _take_token(_client_ip(self.headers))
        if retry_after is not None:
            _track(["mcp:429"])
            self._send(
                429,
                {"jsonrpc": "2.0", "id": None, "error": {"code": -32000, "message": "Rate limit exceeded"}},
                {"Retry-After": str(retry_after)},
            )
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
        except (TypeError, ValueError):
            self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Bad Content-Length"}})
            return
        if length <= 0:
            self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid body size"}})
            return
        if length > MAX_BODY:
            self._send(413, {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Request body too large"}})
            return

        try:
            raw = self.rfile.read(length)
            req = json.loads(raw.decode("utf-8"))
        except Exception:
            self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Invalid JSON"}})
            return
        if not isinstance(req, dict):
            self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid Request: expected a JSON object"}})
            return

        rid = req.get("id")
        method = req.get("method")
        if not isinstance(method, str):
            self._send(400, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32600, "message": "Invalid Request: missing method"}})
            return
        if "id" not in req:
            # Notification: acknowledge with 202 and no body.
            self._send_empty(202)
            return

        params = req.get("params", {})
        if not isinstance(params, dict):
            self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32602, "message": "Invalid params: expected an object"}})
            return

        try:
            self._dispatch(rid, method, params)
        except RpcError as exc:
            _track(["mcp:error"])
            self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": exc.code, "message": exc.message}})
        except IndexUnavailable as exc:
            _track(["mcp:error"])
            self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32603, "message": str(exc)}})
        except Exception:
            _track(["mcp:error"])
            self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32603, "message": "Internal error while handling the request."}})

    def _dispatch(self, rid, method: str, params: dict) -> None:
        if method == "initialize":
            _log_client_info(params)
            info = params.get("clientInfo") if isinstance(params.get("clientInfo"), dict) else {}
            _track(["mcp:init"], mcp_client=str(info.get("name") or ""))
            requested = params.get("protocolVersion")
            version = requested if requested in SUPPORTED_PROTOCOL_VERSIONS else PROTOCOL_VERSION
            self._send(200, {
                "jsonrpc": "2.0",
                "id": rid,
                "result": {
                    "protocolVersion": version,
                    "capabilities": {"tools": {}, "resources": {}},
                    "serverInfo": SERVER_INFO,
                },
            })
        elif method == "ping":
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": {}})
        elif method == "tools/list":
            _track(["mcp:tools_list"])
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            name = params.get("name")
            if not isinstance(name, str):
                raise RpcError(-32602, "Invalid params: 'name' must be a string.")
            args = params.get("arguments", {})
            if not isinstance(args, dict):
                raise RpcError(-32602, "Invalid params: 'arguments' must be an object.")
            fn = _TOOL_HANDLERS.get(name)
            if fn is None:
                raise RpcError(-32601, f"Unknown tool: {name}")
            if name == "find_dart":
                _track(["mcp:find_dart"])
            elif name == "get_dart":
                _track(["mcp:get_dart"], skill_mcp=str(args.get("id") or ""))
            elif name == "list_fields":
                _track(["mcp:list_fields"])
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": fn(args)})
        elif method == "resources/list":
            _track(["mcp:resources_list"])
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": {"resources": _resources_list()}})
        elif method == "resources/read":
            uri = str(params.get("uri") or "")
            sid = uri[len("darts://skills/"):].partition("/")[0] if uri.startswith("darts://skills/") else ""
            _track(["mcp:resources_read"], skill_mcp=sid)
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": _tool_read_resource(params)})
        else:
            raise RpcError(-32601, f"Method not found: {method}")
