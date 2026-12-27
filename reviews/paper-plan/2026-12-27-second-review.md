# Second review: `paper-plan`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `paper-plan`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (12), `LICENSE` (21), `SKILL.md` (402), `source.json` (76)
- **blockers:**
  - `SKILL.md:66,79,88` + `source.json:54-60` (§5 / `R12` / `R13`): Optional `--style-ref` workflow reads `$HOME/.aris/repo` (outside `working-folder`), runs unbundled `extract_paper_style.py`, and accepts arbitrary `http(s)` URLs, whereas `source.json` declares `filesystem.read: "working-folder"` and `network: ["arxiv.org"]`. **Fix:** Document/constrain `--style-ref` network/path scope or update capability declaration in `source.json` (and note external helper is unbundled).
  - `SKILL.md:5,317-341` + `source.json:58-60` (§5 / `R12`): Step 6 sends the complete paper outline to external MCP reviewer backends (`mcp__codex__codex`, etc.), not declared in `source.json` `network`. **Fix:** Declare external MCP reviewer backend egress (and require user confirmation before sending draft content if not already configured by user).
- **notes:**
  - `SKILL.md:48-49,94,151,176` reference `shared-references/...` in plain text (already stripped of relative links per `CHANGES.md`, OK under `R9`).
  - `SKILL.md:74` mentions `bash tools/install_aris.sh or smart_update.sh` in an error message.
  - `SKILL.md:382` chunked Bash write fallback properly tells the user (`R2` fix applied).
- **summary:** Paper outline planner with sound citation/evidence rules and R2/R9 fixes already applied, but its `source.json` capability declaration omits `$HOME/.aris/repo` reads, arbitrary `http(s)` `--style-ref` URLs, and external MCP reviewer egress.
