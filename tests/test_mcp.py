"""Unit tests for the remote MCP server in api/mcp.py.

No sockets: a handler instance is built with object.__new__ and given a fake
rfile/wfile/headers plus recording send_response/send_header/end_headers, which
is enough to exercise the real request handling end to end.
"""
from __future__ import annotations

import email.message
import io
import json
import os
import tempfile
import unittest
from unittest import mock

from api import mcp
from api._search import search as shared_search

ITEMS = [
    {
        "id": "pdf",
        "n": "PDF Toolkit",
        "d": "Work with pdf documents: extract, merge and summarise.",
        "m": "Productivity",
        "r": "General",
        "kw": "pdf extract merge",
        "k": "A",
    },
    {
        "id": "jira-sprint-report",
        "n": "Jira Sprint Report",
        "d": "Build sprint reports from jira tickets and backlogs.",
        "m": "Product",
        "r": "Product Manager",
        "kw": "jira sprint agile scrum report",
        "k": "B",
    },
    {
        "id": "budget-helper",
        "n": "Budget Helper",
        "d": "Track a household budget and expenses.",
        "m": "Finance",
        "r": "Personal Finance",
        "kw": "budget money expenses",
        "k": "A",
    },
]


def _handler(body: bytes = b"", headers: dict | None = None):
    h = object.__new__(mcp.handler)
    h.rfile = io.BytesIO(body)
    h.wfile = io.BytesIO()
    h.headers = email.message.Message()
    for key, value in (headers or {}).items():
        h.headers[key] = value
    if not headers or "Content-Length" not in headers:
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


def _rpc(method: str, params=None, rid=1):
    req = {"jsonrpc": "2.0", "id": rid, "method": method}
    if params is not None:
        req["params"] = params
    return req


def _tool_call(name: str, arguments=None, rid=1):
    params = {"name": name}
    if arguments is not None:
        params["arguments"] = arguments
    return _rpc("tools/call", params, rid)


def _write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


class McpTest(unittest.TestCase):
    def setUp(self) -> None:
        mcp._RATE_BUCKETS.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.skills = os.path.join(self.tmp.name, "skills")
        skill = os.path.join(self.skills, "pdf")
        _write(os.path.join(skill, "SKILL.md"), "# PDF skill\n\nUse the pdf tool.\n")
        _write(os.path.join(skill, "source.json"), json.dumps({"name": "PDF Toolkit", "risk_class": "B", "licence": "MIT"}))
        _write(os.path.join(skill, "references", "guide.md"), "guide text\n")
        _write(os.path.join(skill, "scripts", "tool.py"), "print('hi')\n")

    def _patch_skills(self):
        return mock.patch.object(mcp, "SKILLS_DIR", self.skills)

    def _patch_index(self, items=None):
        return mock.patch.object(mcp, "_load_index", return_value=list(items or ITEMS))

    # -- initialize / protocol ------------------------------------------------

    def test_initialize_echoes_supported_version(self) -> None:
        for version in mcp.SUPPORTED_PROTOCOL_VERSIONS:
            with self.subTest(version=version):
                _, res = _post(_rpc("initialize", {"protocolVersion": version}))
                self.assertEqual(res["result"]["protocolVersion"], version)
                caps = res["result"]["capabilities"]
                self.assertIn("tools", caps)
                self.assertIn("resources", caps)

    def test_initialize_falls_back_to_newest(self) -> None:
        _, res = _post(_rpc("initialize", {"protocolVersion": "1999-01-01"}))
        self.assertEqual(res["result"]["protocolVersion"], mcp.PROTOCOL_VERSION)
        self.assertEqual(mcp.PROTOCOL_VERSION, mcp.SUPPORTED_PROTOCOL_VERSIONS[0])

    def test_tools_list(self) -> None:
        _, res = _post(_rpc("tools/list"))
        tools = res["result"]["tools"]
        self.assertEqual([t["name"] for t in tools], ["find_dart", "get_dart", "list_fields"])
        for tool in tools:
            self.assertIn("inputSchema", tool)

    def test_accept_header_is_lenient(self) -> None:
        h, res = _post(_rpc("ping"), {"Accept": "text/event-stream"})
        self.assertEqual(h.status, 200)
        self.assertEqual(res["result"], {})

    # -- find_dart -----------------------------------------------------------

    def test_find_dart_uses_shared_search(self) -> None:
        query = "jira sprint report"
        expected = [it["id"] for it in shared_search(ITEMS, query)[:5]]
        with self._patch_index(), mock.patch.object(mcp, "_search_skills", wraps=shared_search) as spy:
            _, res = _post(_tool_call("find_dart", {"query": query}))
        self.assertTrue(spy.called)
        matches = json.loads(res["result"]["content"][0]["text"])["matches"]
        self.assertEqual([m["id"] for m in matches], expected)
        self.assertEqual(matches[0]["id"], "jira-sprint-report")
        self.assertEqual(matches[0]["risk_class"], "B")
        self.assertEqual(matches[0]["url"], "https://darts.surf/skills/jira-sprint-report/")
        self.assertEqual(set(matches[0]), {
            "id", "name", "description", "field", "risk_class",
            "licence", "author", "source_url", "url",
        })

    def test_find_dart_limit(self) -> None:
        with self._patch_index():
            _, res = _post(_tool_call("find_dart", {"query": "pdf", "limit": 1}))
        self.assertEqual(len(json.loads(res["result"]["content"][0]["text"])["matches"]), 1)

    def test_find_dart_bad_limit_is_error(self) -> None:
        for bad in ("abc", 0, 11, True, 2.5):
            with self.subTest(limit=bad), self._patch_index():
                _, res = _post(_tool_call("find_dart", {"query": "pdf", "limit": bad}))
                self.assertTrue(res["result"]["isError"])

    def test_find_dart_missing_or_bad_query(self) -> None:
        for args in ({}, {"query": ""}, {"query": 42}, {"query": "   "}):
            with self.subTest(args=args):
                _, res = _post(_tool_call("find_dart", args))
                self.assertTrue(res["result"]["isError"])

    def test_find_dart_long_query_is_capped(self) -> None:
        long_query = "pdf " * 400
        with self._patch_index(), mock.patch.object(mcp, "_search_skills", wraps=shared_search) as spy:
            _, res = _post(_tool_call("find_dart", {"query": long_query}))
        self.assertNotIn("isError", res["result"])
        self.assertLessEqual(len(spy.call_args[0][1]), mcp.MAX_QUERY)

    def test_find_dart_structured_filters(self) -> None:
        enriched = [
            {"id": "pdf", "n": "PDF Toolkit", "d": "Work with pdf documents.", "m": "Productivity", "r": "General",
             "mi": "productivity", "ri": "general", "k": "A", "l": "MIT", "u": "https://github.com/a/b", "nw": False},
            {"id": "jira-sprint-report", "n": "Jira Sprint Report", "d": "Build sprint reports.", "m": "Product",
             "r": "Product Manager", "mi": "product", "ri": "product-manager", "k": "B", "l": "Apache-2.0",
             "u": "https://github.com/c/d", "nw": False},
            {"id": "budget-helper", "n": "Budget Helper", "d": "Track a household budget.", "m": "Finance",
             "r": "Personal Finance", "mi": "finance", "ri": "personal-finance", "k": "C", "l": "MIT",
             "u": "https://github.com/e/f", "nw": True},
        ]
        with self._patch_index(enriched):
            _, res = _post(_tool_call("find_dart", {"risk_class": "b", "limit": 5}))
            matches = json.loads(res["result"]["content"][0]["text"])["matches"]
            self.assertEqual([m["id"] for m in matches], ["jira-sprint-report"])
            self.assertEqual(matches[0]["licence"], "Apache-2.0")
            self.assertEqual(matches[0]["author"], "")
            self.assertEqual(matches[0]["source_url"], "https://github.com/c/d")

            _, res = _post(_tool_call("find_dart", {"market": "finance", "network": True}))
            matches = json.loads(res["result"]["content"][0]["text"])["matches"]
            self.assertEqual([m["id"] for m in matches], ["budget-helper"])

            _, res = _post(_tool_call("find_dart", {"licence": "mit"}))
            matches = json.loads(res["result"]["content"][0]["text"])["matches"]
            self.assertEqual({m["id"] for m in matches}, {"pdf", "budget-helper"})

            _, res = _post(_tool_call("find_dart", {"query": "budget", "risk_class": "A"}))
            matches = json.loads(res["result"]["content"][0]["text"])["matches"]
            self.assertEqual(matches, [])

    def test_find_dart_bad_filters(self) -> None:
        for args in ({"risk_class": "D"}, {"network": "yes"}, {"market": 3}, {"licence": ["MIT"]},
                     {"role": "x" * 121}):
            with self.subTest(args=args), self._patch_index():
                _, res = _post(_tool_call("find_dart", args))
                self.assertTrue(res["result"]["isError"])

    def test_initialize_logs_aggregate_client_info_only(self) -> None:
        payload = _rpc("initialize", {"protocolVersion": mcp.PROTOCOL_VERSION,
                                      "clientInfo": {"name": "opencode", "version": "1.2.3", "extra": "ignored"}})
        buf = io.StringIO()
        with mock.patch("sys.stdout", buf):
            h, res = _post(payload)
        self.assertEqual(h.status, 200)
        self.assertIn("result", res)
        line = buf.getvalue().strip().splitlines()[-1]
        logged = json.loads(line)
        self.assertEqual(logged, {"event": "mcp_client_info", "client": "opencode", "version": "1.2.3"})

    def test_index_unavailable_is_32603(self) -> None:
        with mock.patch.object(mcp, "_INDEX_CACHE", None), \
                mock.patch.object(mcp, "_fetch_index", side_effect=OSError("boom")) as fetch:
            _, res = _post(_tool_call("find_dart", {"query": "pdf"}))
        self.assertEqual(fetch.call_count, 2)  # one retry
        self.assertEqual(res["error"]["code"], -32603)
        self.assertIn("temporarily unavailable", res["error"]["message"])

    # -- get_dart ------------------------------------------------------------

    def test_get_dart_manifest_and_zip(self) -> None:
        with self._patch_skills(), self._patch_index():
            _, res = _post(_tool_call("get_dart", {"id": "pdf"}))
        text = res["result"]["content"][0]["text"]
        self.assertIn("# PDF Toolkit (pdf)", text)
        self.assertIn("Use the pdf tool.", text)
        self.assertIn("## Files in this skill", text)
        self.assertIn("- references/guide.md", text)
        self.assertIn("- scripts/tool.py", text)
        self.assertNotIn("- source.json", text)
        self.assertIn("https://darts.surf/downloads/dart-pdf.zip", text)
        self.assertGreater(text.index("## Files in this skill"), text.index("Use the pdf tool."))

    def test_get_dart_invalid_or_unknown_id(self) -> None:
        with self._patch_index():
            for skill_id in ("../etc", "No Spaces", 42, "not-in-index"):
                with self.subTest(skill_id=skill_id):
                    _, res = _post(_tool_call("get_dart", {"id": skill_id}))
                    self.assertTrue(res["result"]["isError"])

    # -- list_fields ---------------------------------------------------------

    def test_list_fields(self) -> None:
        with self._patch_index():
            _, res = _post(_tool_call("list_fields", {}))
        data = json.loads(res["result"]["content"][0]["text"])
        self.assertEqual(data["total"], 3)
        self.assertEqual(data["fields"], [
            {"field": "Productivity", "count": 1},
            {"field": "Product", "count": 1},
            {"field": "Finance", "count": 1},
        ])

    # -- resources -----------------------------------------------------------

    def test_resources_list_one_per_skill(self) -> None:
        items = [dict(ITEMS[0], id=f"skill-{i:02d}", n=f"Skill {i}") for i in range(25)]
        with self._patch_index(items):
            _, res = _post(_rpc("resources/list"))
        resources = res["result"]["resources"]
        self.assertEqual(len(resources), 25)
        self.assertEqual(resources[0]["uri"], "darts://skills/skill-00/SKILL.md")
        self.assertEqual(resources[0]["mimeType"], "text/markdown")

    def test_resources_read_valid(self) -> None:
        with self._patch_skills():
            _, res = _post(_rpc("resources/read", {"uri": "darts://skills/pdf/references/guide.md"}))
        content = res["result"]["contents"][0]
        self.assertEqual(content["uri"], "darts://skills/pdf/references/guide.md")
        self.assertEqual(content["mimeType"], "text/markdown")
        self.assertEqual(content["text"], "guide text\n")

    def test_resources_read_rejects_traversal(self) -> None:
        _write(os.path.join(self.skills, "secret.txt"), "secret")
        uris = [
            "darts://skills/pdf/../secret.txt",
            "darts://skills/pdf/..%2Fsecret.txt",
            "darts://skills/pdf/%2E%2E/secret.txt",
            "darts://skills/pdf//SKILL.md",
            "darts://skills/pdf/C:/Windows/win.ini",
            "darts://skills/pdf/..\\..\\secret.txt",
        ]
        with self._patch_skills():
            for uri in uris:
                with self.subTest(uri=uri):
                    _, res = _post(_rpc("resources/read", {"uri": uri}))
                    self.assertNotIn("result", res)
                    self.assertEqual(res["error"]["code"], -32602)

    def test_resources_read_rejects_oversized(self) -> None:
        _write(os.path.join(self.skills, "pdf", "big.md"), "a" * (mcp.MAX_RESOURCE_BYTES + 1))
        with self._patch_skills():
            _, res = _post(_rpc("resources/read", {"uri": "darts://skills/pdf/big.md"}))
        self.assertEqual(res["error"]["code"], -32602)
        self.assertIn("too large", res["error"]["message"])

    def test_resources_read_rejects_non_text(self) -> None:
        _write(os.path.join(self.skills, "pdf", "blob.bin"), "not text")
        with self._patch_skills():
            _, res = _post(_rpc("resources/read", {"uri": "darts://skills/pdf/blob.bin"}))
        self.assertEqual(res["error"]["code"], -32602)

    def test_resources_read_missing_file(self) -> None:
        with self._patch_skills():
            _, res = _post(_rpc("resources/read", {"uri": "darts://skills/pdf/nope.md"}))
        self.assertNotIn("result", res)
        self.assertEqual(res["error"]["code"], -32002)

    # -- request validation --------------------------------------------------

    def test_params_list_is_32602(self) -> None:
        for params in ([], None, "x", 3):
            with self.subTest(params=params):
                _, res = _post({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": params})
                self.assertEqual(res["error"]["code"], -32602)

    def test_arguments_null_is_32602(self) -> None:
        _, res = _post(_rpc("tools/call", {"name": "find_dart", "arguments": None}))
        self.assertEqual(res["error"]["code"], -32602)

    def test_arguments_string_is_32602(self) -> None:
        _, res = _post(_tool_call("find_dart", "not-an-object"))
        self.assertEqual(res["error"]["code"], -32602)

    def test_top_level_list_body(self) -> None:
        h, res = _post([_rpc("ping")])
        self.assertEqual(h.status, 400)
        self.assertEqual(res["error"]["code"], -32600)

    def test_unknown_tool(self) -> None:
        _, res = _post(_tool_call("nope", {}))
        self.assertEqual(res["error"]["code"], -32601)

    def test_unknown_method(self) -> None:
        _, res = _post(_rpc("nope/nope"))
        self.assertEqual(res["error"]["code"], -32601)

    def test_notification_202_no_body(self) -> None:
        h, res = _post({"jsonrpc": "2.0", "method": "notifications/initialized"})
        self.assertEqual(h.status, 202)
        self.assertIsNone(res)
        self.assertEqual(h.wfile.getvalue(), b"")

    def test_invalid_json_400(self) -> None:
        h, res = _post(b"{not json")
        self.assertEqual(h.status, 400)
        self.assertEqual(res["error"]["code"], -32700)

    def test_oversized_body_413(self) -> None:
        h, res = _post(b"x", {"Content-Length": str(mcp.MAX_BODY + 1)})
        self.assertEqual(h.status, 413)
        self.assertEqual(res["error"]["code"], -32600)

    # -- HTTP methods --------------------------------------------------------

    def test_get_is_405_without_status_payload(self) -> None:
        h = _handler()
        h.do_GET()
        self.assertEqual(h.status, 405)
        self.assertIn(("Allow", "POST"), h.response_headers)
        self.assertIn(("Access-Control-Allow-Origin", "*"), h.response_headers)
        body = json.loads(h.wfile.getvalue())
        self.assertNotIn("tools", body)
        self.assertIn("hint", body)

    def test_options_cors(self) -> None:
        h = _handler()
        h.do_OPTIONS()
        self.assertEqual(h.status, 204)
        headers = dict(h.response_headers)
        self.assertEqual(headers["Access-Control-Allow-Origin"], "*")
        self.assertEqual(headers["Access-Control-Allow-Methods"], "POST, OPTIONS")
        self.assertEqual(
            headers["Access-Control-Allow-Headers"],
            "Content-Type, Mcp-Session-Id, MCP-Protocol-Version",
        )
        self.assertEqual(headers["Access-Control-Max-Age"], "86400")
        self.assertEqual(h.wfile.getvalue(), b"")

    def test_json_response_has_cors(self) -> None:
        h, _ = _post(_rpc("ping"))
        self.assertIn(("Access-Control-Allow-Origin", "*"), h.response_headers)

    # -- rate limit ----------------------------------------------------------

    def test_rate_limit_429(self) -> None:
        headers = {"x-forwarded-for": "203.0.113.9, 10.0.0.1", "x-real-ip": "10.0.0.2"}
        last = None
        for _ in range(mcp.RATE_LIMIT):
            h, _res = _post(_rpc("ping"), headers)
            self.assertEqual(h.status, 200)
        last, res = _post(_rpc("ping"), headers)
        self.assertEqual(last.status, 429)
        self.assertIn("Retry-After", dict(last.response_headers))
        self.assertEqual(res["error"]["code"], -32000)

    def test_rate_limit_is_per_ip(self) -> None:
        for _ in range(mcp.RATE_LIMIT):
            _post(_rpc("ping"), {"x-real-ip": "198.51.100.1"})
        h, _ = _post(_rpc("ping"), {"x-real-ip": "198.51.100.2"})
        self.assertEqual(h.status, 200)
        h, _ = _post(_rpc("ping"), {"x-real-ip": "198.51.100.1"})
        self.assertEqual(h.status, 429)


if __name__ == "__main__":
    unittest.main()
