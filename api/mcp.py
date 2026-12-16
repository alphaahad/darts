"""Vercel Serverless Function: /api/mcp

Remote Streamable HTTP MCP server (JSON-RPC 2.0) for Darts (https://darts.surf).
Exposes find_dart, get_dart, and list_fields over 1,018 safety-reviewed skills.
Standard library only.
"""
from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler

MAX_BODY = 32768
PROTOCOL_VERSION = "2025-03-26"
SERVER_INFO = {"name": "darts-mcp", "version": "1.0.0"}
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,79}$")
REPO_RAW = "https://raw.githubusercontent.com/alphaahad/darts/main"

_INDEX_CACHE: list[dict] | None = None


def _load_index() -> list[dict]:
    global _INDEX_CACHE
    if _INDEX_CACHE is not None:
        return _INDEX_CACHE

    local_path = os.path.join(os.path.dirname(__file__), "..", "site", "dist", "search-index.json")
    if os.path.exists(local_path):
        with open(local_path, encoding="utf-8") as f:
            data = json.load(f)
            _INDEX_CACHE = data if isinstance(data, list) else data.get("skills", [])
            return _INDEX_CACHE

    req = urllib.request.Request("https://darts.surf/search-index.json", headers={"User-Agent": "Darts-MCP/1.0"})
    with urllib.request.urlopen(req, timeout=8) as r:
        data = json.loads(r.read().decode("utf-8"))
        _INDEX_CACHE = data if isinstance(data, list) else data.get("skills", [])
        return _INDEX_CACHE


def _read_skill_file(skill_id: str, filename: str) -> str | None:
    local_path = os.path.join(os.path.dirname(__file__), "..", "skills", skill_id, filename)
    if os.path.exists(local_path):
        with open(local_path, encoding="utf-8") as f:
            return f.read()
    url = f"{REPO_RAW}/skills/{skill_id}/{filename}"
    req = urllib.request.Request(url, headers={"User-Agent": "Darts-MCP/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=8) as r:
            return r.read().decode("utf-8")
    except urllib.error.HTTPError:
        return None


def _tool_find_dart(args: dict) -> dict:
    query = str(args.get("query") or "").strip().lower()
    if not query:
        return {"isError": True, "content": [{"type": "text", "text": "Missing required 'query' string."}]}
    try:
        limit = int(args.get("limit", 5))
    except (TypeError, ValueError):
        return {"isError": True, "content": [{"type": "text", "text": "Invalid 'limit': must be an integer between 1 and 10."}]}
    limit = max(1, min(limit, 10))
    tokens = [t for t in re.split(r"[^a-z0-9]+", query) if len(t) >= 2]

    scored = []
    for item in _load_index():
        name = str(item.get("n") or item.get("name") or "")
        desc = str(item.get("d") or item.get("description") or "")
        kw = str(item.get("kw") or item.get("keywords") or "")
        field = f"{item.get('m', '')} / {item.get('r', '')}"
        hay_name = name.lower()
        hay_all = f"{hay_name} {desc.lower()} {kw.lower()} {field.lower()}"
        score = 0
        if query in hay_name:
            score += 12
        elif query in hay_all:
            score += 6
        for tok in tokens:
            if tok in hay_name:
                score += 4
            elif tok in hay_all:
                score += 2
        if score > 0:
            scored.append((score, item))

    scored.sort(key=lambda x: -x[0])
    matches = [
        {
            "id": it.get("id"),
            "name": it.get("n") or it.get("name"),
            "description": it.get("d") or it.get("description"),
            "field": f"{it.get('m', '')} / {it.get('r', '')}".strip(" /"),
            "risk_class": it.get("c") or it.get("risk_class") or "A",
            "url": f"https://darts.surf/skills/{it.get('id')}/",
        }
        for _, it in scored[:limit]
    ]
    return {"content": [{"type": "text", "text": json.dumps({"matches": matches}, indent=2)}]}


def _tool_get_dart(args: dict) -> dict:
    skill_id = str(args.get("id") or "").strip().lower()
    if not ID_RE.match(skill_id):
        return {"isError": True, "content": [{"type": "text", "text": "Invalid skill id."}]}

    # Ensure skill is approved in the public index
    approved_ids = {it.get("id") for it in _load_index()}
    if skill_id not in approved_ids:
        return {"isError": True, "content": [{"type": "text", "text": f"Skill '{skill_id}' not found in approved registry."}]}

    skill_md = _read_skill_file(skill_id, "SKILL.md")
    if not skill_md:
        return {"isError": True, "content": [{"type": "text", "text": f"Could not load SKILL.md for '{skill_id}'."}]}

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
            f"\n\n[DARTS SAFETY NOTICE: Class {risk} skill — may reference local scripts or network domains. "
            "Review commands/URLs and confirm with the user before executing.]\n"
        )
    header = (
        f"# {meta.get('name', skill_id)} ({skill_id})\n"
        f"Risk Class: {risk} | Licence: {meta.get('licence', 'See source')} | "
        f"URL: https://darts.surf/skills/{skill_id}/{note}\n\n"
    )
    return {"content": [{"type": "text", "text": header + skill_md}]}


def _tool_list_fields(_args: dict) -> dict:
    counts: dict[str, int] = {}
    for it in _load_index():
        m = str(it.get("m") or "other")
        counts[m] = counts.get(m, 0) + 1
    fields = [{"field": k, "count": v} for k, v in sorted(counts.items(), key=lambda x: -x[1])]
    return {"content": [{"type": "text", "text": json.dumps({"total": len(_load_index()), "fields": fields}, indent=2)}]}


TOOLS = [
    {
        "name": "find_dart",
        "description": "Search Darts' 1,018 safety-reviewed AI skills by natural-language task or keyword.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Task description or keywords (e.g. 'sprint reports from jira')."},
                "limit": {"type": "integer", "description": "Max results (1-10, default 5)."},
            },
            "required": ["query"],
        },
    },
    {
        "name": "get_dart",
        "description": "Fetch the pinned, safety-reviewed SKILL.md instructions for an approved Darts skill by id.",
        "inputSchema": {
            "type": "object",
            "properties": {"id": {"type": "string", "description": "Skill id from find_dart (e.g. 'write-spec')."}},
            "required": ["id"],
        },
    },
    {
        "name": "list_fields",
        "description": "List all 19 fields in Darts with approved skill counts.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


class handler(BaseHTTPRequestHandler):
    def _send(self, code: int, payload: dict) -> None:
        raw = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        self._send(200, {
            "name": "darts-mcp",
            "version": "1.0.0",
            "endpoint": "https://darts.surf/api/mcp",
            "tools": [t["name"] for t in TOOLS],
        })

    def do_POST(self) -> None:
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Bad Content-Length"}})
            return
        if length <= 0 or length > MAX_BODY:
            self._send(413 if length > MAX_BODY else 400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid body size"}})
            return
        try:
            req = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Invalid JSON"}})
            return
        if not isinstance(req, dict):
            self._send(400, {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid Request: expected a JSON object"}})
            return

        rid = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}
        if not isinstance(params, dict):
            self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32602, "message": "Invalid params: expected an object"}})
            return

        if method == "initialize":
            self._send(200, {
                "jsonrpc": "2.0",
                "id": rid,
                "result": {
                    "protocolVersion": PROTOCOL_VERSION,
                    "capabilities": {"tools": {}},
                    "serverInfo": SERVER_INFO,
                },
            })
        elif method == "notifications/initialized":
            self.send_response(204)
            self.end_headers()
        elif method == "ping":
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": {}})
        elif method == "tools/list":
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            name = params.get("name")
            args = params.get("arguments") or {}
            if not isinstance(args, dict):
                self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32602, "message": "Invalid params: 'arguments' must be an object"}})
                return
            try:
                if name == "find_dart":
                    res = _tool_find_dart(args)
                elif name == "get_dart":
                    res = _tool_get_dart(args)
                elif name == "list_fields":
                    res = _tool_list_fields(args)
                else:
                    self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Unknown tool: {name}"}})
                    return
            except Exception:
                self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32603, "message": "Internal error while running the tool."}})
                return
            self._send(200, {"jsonrpc": "2.0", "id": rid, "result": res})
        else:
            self._send(200, {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"Method not found: {method}"}})
