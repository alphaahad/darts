# Second review: `diagnose-flow`

- Reviewer: independent AI second review (`research` subagent, Chunk 3, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### 5. `diagnose-flow`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (75 lines), `SKILL.md` (72 lines), `LICENSE` (21 lines)
- **blockers:**
  - `SKILL.md:7` (`SAFETY.md` §2.3 least privilege, §5, `R3`/`R16` risk): `allowed-tools` grants `Bash`, `Write`, and ~63 MCP tools including destructive/mutating tools unused by the workflow (`delete_flow`, `delete_connection`, `cancel_all_runs`, `publish_flow`, `disable_flow`, `create_flow`, `run_flow`, `resubmit_run`, `invoke_operation`, `run_desktop_flow`, `switch_account`). In runtimes that auto-approve `allowed-tools`, this bypasses prompts for unneeded destructive actions and conflicts with `executes_code: false`. **Fix:** Trim `allowed-tools` strictly to the read-only diagnostic tools plus `edit_flow`, `preview_update`, and `update_flow` used in `SKILL.md:41-72`.
- **notes:**
  - `source.json:57` lists `"credentials": ["POWER_AUTOMATE_MICROSOFT_SIGNIN"]`, which is a synthetic label rather than an env var read by the skill (uses pre-authenticated FlowAgent MCP).
  - `SKILL.md:37` references an unbundled `setup` skill.
  - Confirmation boundary in body (`SKILL.md:15-27, 72`) is exemplary (preview + separate approval before repair; no bypassing denied reads; omits sensitive values).
- **summary:** Well-scoped diagnostic instructions with strong human-approval guardrails, but frontmatter `allowed-tools` grants vastly over-broad shell and destructive MCP access.
