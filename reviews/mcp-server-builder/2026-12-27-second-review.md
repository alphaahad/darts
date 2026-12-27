# Second review: `mcp-server-builder`

- Reviewer: independent AI second review (`research` subagent, Chunk 5, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `mcp-server-builder`
- **risk_class_declared / recommended:** `B` / `B`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `README.md` (50), `SKILL.md` (100), `source.json` (72), `references/openapi-extraction-guide.md` (34), `references/production-hardening-guide.md` (78), `references/python-server-template.md` (22), `references/typescript-server-template.md` (19), `references/validation-checklist.md` (30), `scripts/mcp_validator.py` (186), `scripts/openapi_to_mcp.py` (284)
- **blockers:**
  - `scripts/openapi_to_mcp.py:175,203-206,216` — **SAFETY.md §8 Checklist C (safe input handling / code injection in generated output, CWE-94)**: Interpolates untrusted OpenAPI `summary`/`description` and `--server-name` directly into Python triple-quoted docstrings (`"""{tool['description']}"""`) and TypeScript single-quoted literals (`'{tool['description']}'`, `'{server_name}'`) without escaping, enabling arbitrary code injection into generated `server.py`/`server.ts`. **Fix:** Escape with `repr()`/`json.dumps()` for Python and `json.dumps()` for TypeScript; record edits in `CHANGES.md` and top-of-file notice.
- **notes:** `scripts/mcp_validator.py` is clean stdlib-only. `openapi_to_mcp.py` uses `yaml.safe_load` safely. `README.md:37,43,49` show manual `cp -R` install paths for Claude/Codex/OpenClaw (harmless doc examples).
- **summary:** Compact Class B stdlib OpenAPI-to-MCP scaffolder with a straightforward escaping bug in generated code strings; fixable in a few lines with `repr()`/`json.dumps()`.
