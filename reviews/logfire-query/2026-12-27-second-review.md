# Second review: `logfire-query`

- Reviewer: independent AI second review (`research` subagent, Chunk 5, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `logfire-query`
- **risk_class_declared / recommended:** `C` / `C`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (234), `source.json` (80), `references/client-usage.md` (294), `references/schema.md` (197)
- **blockers:**
  - `source.json:50` — **SAFETY.md §5 (`executes_code` mismatch)**: Declares `executes_code: false`, but `SKILL.md:125-127,138,175,204-205` and `references/client-usage.md:227-246` invoke the `logfire` CLI and `curl`. **Fix:** Set `executes_code` to `["logfire", "curl"]` (or `["bash"]`).
  - `SKILL.md:119-120`, `references/client-usage.md:17` — **R4 / §5 (`network` mismatch)**: Instructs the agent to use/follow an unpinned external guide (`https://pydantic.dev/.well-known/agent-skills/logfire-instrumentation/references/auth.md`) on undeclared domain `pydantic.dev`. **Fix:** Remove the external "follow" directive or inline/pin the guide locally (and declare `pydantic.dev` / `logfire.pydantic.dev` if contacted).
- **notes:** Excellent secret hygiene (`-H @-` stdin header in `references/client-usage.md:227-246`, single `LOGFIRE_READ_TOKEN` env var), explicit R4 telemetry-as-data warning (`SKILL.md:145`), and dry-run approval gate (`SKILL.md:143`). Recommend requiring explicit user confirmation before `logfire token read` / `logfire api-key query` (`SKILL.md:204-205`) creates new tokens/keys.
- **summary:** Strong Logfire query guide with good secret and prompt-injection hygiene, needing `source.json` `executes_code` alignment and removal/pinning of the external `pydantic.dev` auth-guide instruction.
