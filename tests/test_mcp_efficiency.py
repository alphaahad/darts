"""Token-efficiency & v3.1 feature tests for api/mcp.py (offline, deterministic)."""
from __future__ import annotations

import email.message
import io
import json
import os
import tempfile
import unittest
from unittest import mock

from api import mcp


def _post(payload):
    body = json.dumps(payload).encode("utf-8")
    h = object.__new__(mcp.handler)
    h.rfile = io.BytesIO(body)
    h.wfile = io.BytesIO()
    h.headers = email.message.Message()
    h.headers["Content-Length"] = str(len(body))
    h.status = None
    h.response_headers = []
    h.send_response = lambda code, message=None: setattr(h, "status", code)
    h.send_header = lambda k, v: h.response_headers.append((k, v))
    h.end_headers = lambda: None
    h.do_POST()
    return h, json.loads(h.wfile.getvalue())


def _rpc(method: str, params=None, rid: int = 1):
    req = {"jsonrpc": "2.0", "id": rid, "method": method}
    if params is not None:
        req["params"] = params
    return req


class McpEfficiencyTest(unittest.TestCase):
    def setUp(self) -> None:
        mcp._RATE_BUCKETS.clear()
        mcp._FILE_CACHE.clear()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.skills = os.path.join(self.tmp.name, "skills")
        sdir = os.path.join(self.skills, "big-skill")
        os.makedirs(os.path.join(sdir, "refs"), exist_ok=True)
        md = (
            "---\nname: big-skill\ndescription: Duplicate frontmatter text.\n---\n\n"
            "# Big Skill\n\nIntro guidance.\n\n"
            "## Quick Start\nRun step 1 and step 2.\n\n"
            "## Deep Reference\n" + ("Detailed line of reference material.\n" * 120)
        )
        with open(os.path.join(sdir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(md)
        with open(os.path.join(sdir, "source.json"), "w", encoding="utf-8") as f:
            json.dump({
                "name": "Big Skill",
                "description": "A comprehensive reference skill.",
                "risk_class": "B",
                "licence": "MIT",
                "authors": [{"name": "Jane Maker"}],
            }, f)
        # Create 20 extra files to verify manifest capping
        for i in range(20):
            with open(os.path.join(sdir, "refs", f"doc-{i:02d}.md"), "w", encoding="utf-8") as f:
                f.write("ref\n")

        self.items = [
            {
                "id": "big-skill",
                "n": "Big Skill",
                "d": "Word " * 90,  # 450 chars -> must be truncated cleanly
                "m": "Engineering",
                "mi": "engineering",
                "r": "Backend",
                "ri": "backend",
                "k": "B",
                "l": "MIT",
                "a": "Jane Maker",
                "u": "https://github.com/example/big-skill",
                "nw": False,
            }
        ] + [
            {
                "id": f"extra-{i:03d}",
                "n": f"Extra {i}",
                "d": f"Extra skill {i}",
                "m": "Everyday",
                "mi": "everyday",
                "r": "General",
                "ri": "general",
                "k": "A",
                "l": "MIT",
                "a": "Author",
                "u": "https://github.com/example/extra",
                "nw": False,
            }
            for i in range(120)
        ]

    def test_resources_templates_and_pagination(self) -> None:
        with mock.patch.object(mcp, "_load_index", return_value=self.items):
            _, tpl = _post(_rpc("resources/templates/list", {}))
            templates = tpl["result"]["resourceTemplates"]
            self.assertEqual(len(templates), 1)
            self.assertEqual(templates[0]["uriTemplate"], "darts://skills/{id}/{path}")

            _, p1 = _post(_rpc("resources/list", {}))
            r1 = p1["result"]
            self.assertEqual(len(r1["resources"]), mcp.RESOURCES_PAGE_SIZE)
            self.assertEqual(r1["nextCursor"], str(mcp.RESOURCES_PAGE_SIZE))

            _, p2 = _post(_rpc("resources/list", {"cursor": r1["nextCursor"]}))
            r2 = p2["result"]
            self.assertEqual(len(r2["resources"]), mcp.RESOURCES_PAGE_SIZE)
            self.assertEqual(r2["nextCursor"], str(mcp.RESOURCES_PAGE_SIZE * 2))

            _, p3 = _post(_rpc("resources/list", {"cursor": r2["nextCursor"]}))
            r3 = p3["result"]
            self.assertEqual(len(r3["resources"]), len(self.items) - mcp.RESOURCES_PAGE_SIZE * 2)
            self.assertNotIn("nextCursor", r3)

            _, bad = _post(_rpc("resources/list", {"cursor": "not-a-number"}))
            self.assertEqual(bad["error"]["code"], -32602)

    def test_find_dart_compact_default_and_include_top(self) -> None:
        with mock.patch.object(mcp, "_load_index", return_value=self.items), \
             mock.patch.object(mcp, "SKILLS_DIR", self.skills):
            # Default limit is now 3 and JSON is compact (no pretty newlines)
            _, res = _post(_rpc("tools/call", {"name": "find_dart", "arguments": {"market": "everyday"}}))
            raw_text = res["result"]["content"][0]["text"]
            self.assertNotIn("\n  ", raw_text)
            matches = json.loads(raw_text)["matches"]
            self.assertEqual(len(matches), 3)

            # Truncated description + single-round-trip include_top=True
            _, top = _post(_rpc("tools/call", {
                "name": "find_dart",
                "arguments": {"query": "big skill", "include_top": True},
            }))
            blocks = top["result"]["content"]
            self.assertEqual(len(blocks), 2)
            m0 = json.loads(blocks[0]["text"])["matches"][0]
            self.assertLessEqual(len(m0["description"]), mcp.MAX_SNIPPET_CHARS + 1)
            skill_text = blocks[1]["text"]
            self.assertIn("# Big Skill (big-skill)", skill_text)
            self.assertIn("DARTS SAFETY NOTICE: Class B", skill_text)
            self.assertIn("Author: Jane Maker", skill_text)
            # Frontmatter stripped & manifest capped
            self.assertNotIn("Duplicate frontmatter text.", skill_text)
            self.assertIn("more (read via resources/read)", skill_text)

    def test_get_dart_outline_and_section_disclosure(self) -> None:
        with mock.patch.object(mcp, "_load_index", return_value=self.items), \
             mock.patch.object(mcp, "SKILLS_DIR", self.skills):
            _, full = _post(_rpc("tools/call", {"name": "get_dart", "arguments": {"id": "big-skill"}}))
            _, out = _post(_rpc("tools/call", {"name": "get_dart", "arguments": {"id": "big-skill", "detail": "outline"}}))
            _, sec = _post(_rpc("tools/call", {"name": "get_dart", "arguments": {"id": "big-skill", "section": "Quick Start"}}))

            full_txt = full["result"]["content"][0]["text"]
            out_txt = out["result"]["content"][0]["text"]
            sec_txt = sec["result"]["content"][0]["text"]

            # Outline is dramatically smaller and preserves safety + credit headers
            self.assertLess(len(out_txt), len(full_txt) * 0.35)
            self.assertIn("DARTS SAFETY NOTICE: Class B", out_txt)
            self.assertIn("Quick Start", out_txt)
            self.assertIn("Deep Reference", out_txt)

            # Section returns only matching section + safety notice
            self.assertIn("Run step 1 and step 2.", sec_txt)
            self.assertNotIn("Detailed line of reference material.", sec_txt)
            self.assertIn("DARTS SAFETY NOTICE: Class B", sec_txt)

    def test_tools_schema_and_list_fields_stay_lean(self) -> None:
        schema_chars = len(json.dumps(mcp.TOOLS, separators=(",", ":")))
        self.assertLess(schema_chars, 2200)
        with mock.patch.object(mcp, "_load_index", return_value=self.items):
            _, res = _post(_rpc("tools/call", {"name": "list_fields", "arguments": {}}))
            txt = res["result"]["content"][0]["text"]
            self.assertNotIn("\n  ", txt)
            parsed = json.loads(txt)
            self.assertEqual(parsed["total"], len(self.items))


if __name__ == "__main__":
    unittest.main()
