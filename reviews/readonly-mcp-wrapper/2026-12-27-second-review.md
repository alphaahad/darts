# Second review: `readonly-mcp-wrapper`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `readonly-mcp-wrapper`
- **risk_class_declared:** B | **risk_class_recommended:** B
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `source.json` (70), `LICENSE` (21), `CHANGES.md` (17), `SKILL.md` (86), `references/server-template.mjs` (110). (Total code: 110 lines.)
- **blockers:** none
- **notes:**
  - `references/server-template.mjs:23-26`: `inside(p)` calls `realpathSync(p)` without `try/catch`; a dangling symlink inside `ROOT` throws `ENOENT` and aborts `listFiles()`.
  - `references/server-template.mjs:36`: `walk()` recurses on `st.isDirectory()` without tracking visited `realpath` directories; a symlink pointing to an ancestor inside `ROOT` would cause infinite recursion.
  - `references/server-template.mjs:70`: `Math.min(Number(args.limit) || 10, 50)` does not clamp negative values (e.g., `limit: -1` returns 1 match before breaking).
  - `references/server-template.mjs:110` logs absolute `ROOT` to stderr on startup (error results in `readDoc` properly omit absolute paths).
- **summary:** Minimal, stdlib-only read-only stdio MCP template with `realpath` containment, extension allow-listing, size/file caps, and zero write/network/process code. `CHANGES.md` and modification notice are properly recorded.
