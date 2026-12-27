"""Phase 3 end-to-end conformance tests (offline, deterministic).

Exercises the remote MCP JSON-RPC endpoint as realistic clients configure it
(Claude Desktop/Code, Cursor, VS Code / Antigravity), the public API v1 over a
local HTTP server, and the single-file `darts` CLI against the real
`signatures/registry.json` and `keys/darts-public-key.json`.
"""
from __future__ import annotations

import contextlib
import email.message
import http.server
import io
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import urllib.parse
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from api import mcp, v1  # noqa: E402
import scan_skill  # noqa: E402

ITEMS = [
    {"id": "pdf", "n": "PDF Toolkit", "d": "Work with pdf documents.",
     "m": "Productivity", "mi": "productivity", "r": "General", "ri": "general",
     "k": "A", "l": "Apache-2.0", "a": "Anthropic", "u": "https://github.com/anthropics/skills",
     "h": "a" * 64, "nw": False},
    {"id": "accessibility-audit", "n": "Accessibility Audit", "d": "Audit a UI for WCAG issues.",
     "m": "Product", "mi": "product", "r": "Design", "ri": "design",
     "k": "A", "l": "MIT", "a": "Mohit Aggarwal", "u": "https://github.com/mohitagw15856/pm-claude-skills",
     "h": "b" * 64, "nw": False},
    {"id": "clinical-research", "n": "Clinical Research", "d": "Design prospective clinical studies.",
     "m": "Science & Engineering", "mi": "science-eng", "r": "Clinical", "ri": "clinical",
     "k": "B", "l": "MIT", "a": "alirezarezvani", "u": "https://github.com/alirezarezvani/claude-skills",
     "h": "c" * 64, "nw": True},
    {"id": "block-deal-monitor", "n": "Block Deal Monitor", "d": "Interpret A-share block trades.",
     "m": "Finance", "mi": "finance", "r": "Investment Research", "ri": "investment-research",
     "k": "B", "l": "Apache-2.0", "a": "FinoGeeks", "u": "https://github.com/yuping322/finskills",
     "h": "d" * 64, "nw": True},
]

# Realistic client configurations (name, version, protocolVersion) taken from
# the documented setup shapes for Claude Desktop/Code, Cursor and VS Code /
# Antigravity. The URL each client uses is asserted against clients.json.
CLIENTS = [
    ("Claude Desktop", "2025-06-18", "claude-desktop"),
    ("Claude Code", "2025-03-26", "claude-code"),
    ("cursor", "2025-06-18", "cursor"),
    ("Visual Studio Code", "2025-06-18", "vscode-copilot"),
    ("Antigravity", "2024-11-05", "antigravity"),
]


def _handler(body: bytes = b"", headers: dict | None = None):
    h = object.__new__(mcp.handler)
    h.rfile = io.BytesIO(body)
    h.wfile = io.BytesIO()
    h.headers = email.message.Message()
    for key, value in (headers or {}).items():
        h.headers[key] = value
    if "Content-Length" not in (headers or {}):
        h.headers["Content-Length"] = str(len(body))
    h.status = None
    h.response_headers = []
    h.send_response = lambda code, message=None: setattr(h, "status", code)
    h.send_header = lambda key, value: h.response_headers.append((key, value))
    h.end_headers = lambda: None
    return h


def _post(payload, headers: dict | None = None):
    body = payload if isinstance(payload, bytes) else json.dumps(payload).encode("utf-8")
    h = _handler(body, headers)
    h.do_POST()
    raw = h.wfile.getvalue()
    return h, (json.loads(raw) if raw else None)


def _rpc(method: str, params=None, rid: int = 1):
    req = {"jsonrpc": "2.0", "id": rid, "method": method}
    if params is not None:
        req["params"] = params
    return req


def _tool(name: str, arguments=None, rid: int = 1):
    return _rpc("tools/call", {"name": name, "arguments": arguments or {}}, rid)


class Phase3ConformanceTest(unittest.TestCase):
    def setUp(self) -> None:
        mcp._RATE_BUCKETS.clear()
        v1._RATE_BUCKETS.clear()
        self.add_patcher = mock.patch.object(mcp, "_load_index", return_value=list(ITEMS))
        self.add_patcher.start()
        self.addCleanup(self.add_patcher.stop)
        self.skills_patch = mock.patch.object(mcp, "SKILLS_DIR", str(ROOT / "skills"))
        self.skills_patch.start()
        self.addCleanup(self.skills_patch.stop)

    # -- client config and registry metadata -----------------------------------

    def test_server_metadata_and_client_configs(self) -> None:
        server = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
        self.assertEqual(server["version"], mcp.SERVER_INFO["version"])
        self.assertEqual(server["remotes"][0]["url"], "https://darts.surf/api/mcp")
        self.assertEqual(server["remotes"][0]["type"], "streamable-http")
        clients = json.loads((ROOT / "site" / "src" / "clients.json").read_text(encoding="utf-8"))
        by_id = {c["id"]: c for c in clients}
        for expected in ("claude-code", "cursor", "vscode-copilot", "opencode", "gemini-cli", "codex"):
            self.assertIn(expected, by_id)
            self.assertIn("https://darts.surf/api/mcp", by_id[expected]["config"])
        for _, _, cid in CLIENTS:
            if cid in by_id:
                self.assertIn("https://darts.surf/api/mcp", by_id[cid]["config"])

    # -- MCP JSON-RPC handshake and tools for each client -----------------------

    def test_initialize_and_tools_list_across_clients(self) -> None:
        for name, version, _cid in CLIENTS:
            with self.subTest(client=name):
                mcp._RATE_BUCKETS.clear()
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    _, init = _post(_rpc("initialize", {
                        "protocolVersion": version,
                        "capabilities": {},
                        "clientInfo": {"name": name, "version": "1.2.3"},
                    }))
                self.assertEqual(init["result"]["protocolVersion"], version)
                self.assertEqual(init["result"]["serverInfo"], mcp.SERVER_INFO)
                self.assertEqual(init["result"]["capabilities"], {"tools": {}, "resources": {}})
                logged = buf.getvalue().strip()
                self.assertTrue(logged)
                event = json.loads(logged)
                self.assertEqual(event, {"event": "mcp_client_info", "client": name, "version": "1.2.3"})

                _, tools = _post(_rpc("tools/list", {}, 2))
                names = [t["name"] for t in tools["result"]["tools"]]
                self.assertEqual(names, ["find_dart", "get_dart", "list_fields"])
                find = next(t for t in tools["result"]["tools"] if t["name"] == "find_dart")
                props = find["inputSchema"]["properties"]
                for key in ("query", "market", "role", "risk_class", "licence", "network", "limit"):
                    self.assertIn(key, props)

    def test_find_dart_structured_filters(self) -> None:
        cases = [
            ({"market": "finance"}, ["block-deal-monitor"]),
            ({"role": "design"}, ["accessibility-audit"]),
            ({"risk_class": "A"}, ["pdf", "accessibility-audit"]),
            ({"licence": "apache-2.0"}, ["pdf", "block-deal-monitor"]),
            ({"network": True}, ["clinical-research", "block-deal-monitor"]),
            ({"network": False}, ["pdf", "accessibility-audit"]),
            ({"market": "finance", "risk_class": "B", "network": True, "licence": "Apache-2.0", "limit": 5},
             ["block-deal-monitor"]),
            ({"query": "pdf"}, ["pdf"]),
        ]
        for args, expected in cases:
            with self.subTest(args=args):
                mcp._RATE_BUCKETS.clear()
                _, res = _post(_tool("find_dart", args))
                self.assertNotIn("error", res)
                self.assertNotIn("isError", res["result"])
                matches = json.loads(res["result"]["content"][0]["text"])["matches"]
                self.assertEqual([m["id"] for m in matches], expected)
                for m in matches:
                    for key in ("id", "name", "description", "field", "risk_class", "licence", "author", "source_url", "url"):
                        self.assertIn(key, m)

    def test_get_dart_list_fields_and_resources(self) -> None:
        _, got = _post(_tool("get_dart", {"id": "pdf"}))
        text = got["result"]["content"][0]["text"]
        # The skill name comes from source.json; pdf has "PDF toolkit" (lowercase 't')
        self.assertIn("# PDF toolkit (pdf)", text)
        self.assertIn("Risk Class: B", text)
        self.assertIn("SKILL.md", text)
        self.assertIn("https://darts.surf/downloads/dart-pdf.zip", text)

        _, fields = _post(_tool("list_fields", {}))
        data = json.loads(fields["result"]["content"][0]["text"])
        self.assertEqual(data["total"], len(ITEMS))
        self.assertEqual(sum(f["count"] for f in data["fields"]), len(ITEMS))

        _, res_list = _post(_rpc("resources/list", {}, 4))
        uris = [r["uri"] for r in res_list["result"]["resources"]]
        self.assertIn("darts://skills/pdf/SKILL.md", uris)
        self.assertTrue(all(u.startswith("darts://skills/") and u.endswith("/SKILL.md") for u in uris))

        _, res_read = _post(_rpc("resources/read", {"uri": "darts://skills/pdf/SKILL.md"}, 5))
        self.assertEqual(res_read["result"]["contents"][0]["mimeType"], "text/markdown")
        self.assertIn("pdf", res_read["result"]["contents"][0]["text"].lower())

    def test_http_preflight_and_validation(self) -> None:
        h = _handler(b"")
        h.do_OPTIONS()
        self.assertEqual(h.status, 204)
        self.assertIn(("Access-Control-Allow-Origin", "*"), h.response_headers)

        h = _handler(b"")
        h.do_GET()
        self.assertEqual(h.status, 405)

        _, bad = _post(_tool("find_dart", {"risk_class": "Z"}))
        self.assertIn("isError", bad["result"])
        _, unknown = _post(_tool("nope", {}))
        self.assertEqual(unknown["error"]["code"], -32601)

    # -- API v1 ----------------------------------------------------------------

    def test_api_v1_credit_fields_and_filters(self) -> None:
        with mock.patch.object(v1, "_load_index", return_value=list(ITEMS)):
            index = v1.route({"route": "index"})
            self.assertEqual(index["api_version"], "v1")
            res = v1.handler.__new__(v1.handler)
            res.path = "/api/v1?route=skills&market=finance&limit=2"
            res.rfile = io.BytesIO(b"")
            res.wfile = io.BytesIO()
            res.headers = email.message.Message()
            res.headers["x-real-ip"] = "198.51.100.10"
            res.status = None
            res.send_response = lambda code, message=None: setattr(res, "status", code)
            res.send_header = lambda key, value: None
            res.end_headers = lambda: None
            res.do_GET()
            self.assertEqual(res.status, 200)
            body = json.loads(res.wfile.getvalue())
            self.assertEqual([s["id"] for s in body["skills"]], ["block-deal-monitor"])
            for s in body["skills"]:
                self.assertEqual(s["credit"]["licence"], s["licence"])
                self.assertEqual(s["credit"]["author"], s["author"])
                self.assertEqual(s["credit"]["source_url"], s["source_url"])
            mk = v1.route({"route": "markets"})
            self.assertEqual(mk["total"], len(ITEMS))
            self.assertIn("credit_notice", v1.route({"route": "export"}))

    # -- CLI end-to-end against the signed registry -----------------------------

    def test_cli_search_install_verify_against_signed_registry(self) -> None:
        pub = json.loads((ROOT / "keys" / "darts-public-key.json").read_text(encoding="utf-8"))
        reg = json.loads((ROOT / "signatures" / "registry.json").read_text(encoding="utf-8"))
        self.assertEqual(pub["key_id"], reg["key_id"])
        self.assertIn("pdf", reg["skills"])
        skill = ROOT / "skills" / "pdf"
        rec = json.loads((skill / "source.json").read_text(encoding="utf-8"))
        sig_entry = reg["skills"]["pdf"]
        self.assertEqual(skill.name, "pdf")
        self.assertEqual(rec["content_sha256"], sig_entry["content_sha256"])
        self.assertEqual(rec["risk_class"], sig_entry["risk_class"])

        # Build a zip identical in layout to scripts/build_site.py's skill zip.
        buf = io.BytesIO()
        files = sorted(p for p in skill.rglob("*")
                       if p.is_file() and not p.is_symlink() and p.relative_to(skill).as_posix() != "source.json")
        with __import__("zipfile").ZipFile(buf, "w", __import__("zipfile").ZIP_DEFLATED) as z:
            for p in files:
                z.writestr(f"pdf/{p.relative_to(skill).as_posix()}", p.read_bytes())
            z.writestr("pdf/CREDITS.txt", "PDF Toolkit\nListed by Darts, a free, non-commercial collection: https://github.com/alphaahad/darts\n")
        zip_bytes = buf.getvalue()

        class LocalApi(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def do_GET(self):
                u = urllib.parse.urlsplit(self.path)
                q = {k: v[-1] for k, v in urllib.parse.parse_qs(u.query).items()}
                if u.path == "/keys/darts-public-key.json":
                    payload = pub
                elif u.path == "/signatures/pdf.json":
                    payload = {"id": "pdf", "key_id": reg["key_id"], "algorithm": reg["algorithm"],
                               "content_sha256": sig_entry["content_sha256"],
                               "risk_class": sig_entry["risk_class"], "signature": sig_entry["signature"]}
                elif u.path == "/downloads/dart-pdf.zip":
                    self.send_response(200)
                    self.send_header("Content-Type", "application/zip")
                    self.send_header("Content-Length", str(len(zip_bytes)))
                    self.end_headers()
                    self.wfile.write(zip_bytes)
                    return
                elif u.path == "/api/v1/skills/pdf":
                    # Use actual risk_class from source.json (B for pdf), not hardcoded
                    with open(ROOT / "skills" / "pdf" / "source.json", encoding="utf-8") as _f:
                        src = json.load(_f)
                    payload = {"id": "pdf", "name": src.get("name", "PDF Toolkit"), "risk_class": src["risk_class"],
                               "content_sha256": sig_entry["content_sha256"],
                               "licence": src.get("license") or src.get("licence", "Apache-2.0"),
                               "author": src.get("author") or "Anthropic",
                               "source_url": src.get("source_url") or "https://github.com/anthropics/skills"}
                elif u.path == "/api/v1/skills":
                    payload = {"api_version": "v1", "total": 1, "count": 1,
                               "skills": [{"id": "pdf", "name": "PDF Toolkit", "risk_class": "A",
                                           "description": "Work with pdf documents.", "credit": {
                                               "author": "Anthropic", "licence": "Apache-2.0",
                                               "source_url": "https://github.com/anthropics/skills"}}]}
                else:
                    self.send_response(404)
                    self.end_headers()
                    return
                raw = json.dumps(payload).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)

        srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), LocalApi)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        self.addCleanup(srv.server_close)
        self.addCleanup(srv.shutdown)
        site = f"http://127.0.0.1:{srv.server_port}"
        env = dict(os.environ, DARTS_SITE=site, PYTHONIOENCODING="utf-8")
        cli = [sys.executable, str(ROOT / "cli" / "darts.py")]
        tmp = pathlib.Path(tempfile.mkdtemp(prefix="darts-cli-conformance-"))
        self.addCleanup(lambda: shutil.rmtree(tmp, ignore_errors=True))

        r = subprocess.run(cli + ["search", "pdf"], env=env, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("pdf", r.stdout)

        r = subprocess.run(cli + ["verify", "pdf"], env=env, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("signature OK: pdf", r.stdout)

        r = subprocess.run(cli + ["install", "pdf", "--dir", str(tmp)], env=env,
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("Verified and installed", r.stdout)

        installed = tmp / "pdf"
        r = subprocess.run(cli + ["verify", str(installed)], env=env,
                           capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("hash OK: pdf", r.stdout)

        # A tampered file must fail verification.
        target = installed / "SKILL.md"
        target.write_text(target.read_text(encoding="utf-8") + "\ntampered\n", encoding="utf-8")
        r = subprocess.run(cli + ["verify", str(installed)], env=env,
                           capture_output=True, text=True, encoding="utf-8")
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("hash mismatch", r.stderr)


if __name__ == "__main__":
    unittest.main()
