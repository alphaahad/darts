# Second review: `supabase`

- Reviewer: independent AI second review (`research` subagent, Chunk 9, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **SEE BELOW**

### `supabase`
- `risk_class_declared`: `C` | `risk_class_recommended`: `C`
- `verdict`: `REQUEST CHANGES`
- `files_read`: `source.json` (83L), `SKILL.md` (155L), `LICENSE` (21L), `CHANGELOG.md` (97L), `references/skill-feedback.md` (17L), `assets/feedback-issue-template.md` (17L)
- `blockers`:
  - `source.json:51` (`SAFETY.md` §5): `capabilities.executes_code` is `false`, while `SKILL.md:83-85,95,104,143,145-146` instructs running `supabase`, `psql`, and `curl`. **Fix:** declare the executed CLIs/shell (e.g. `["bash"]` or explicit CLI list).
  - `source.json:56-59` (`SAFETY.md` §5 / R12): `network` only lists `api.supabase.com` and `mcp.supabase.com`, omitting `supabase.com` (fetched in `SKILL.md:16,28,43,74,76,115,122,150`) and `github.com` (issue filing in `references/skill-feedback.md:11-16`). **Fix:** add both domains to `source.json` `network` (or remove/gate the instructions).
  - `SKILL.md:107-108` (`SAFETY.md` R14): instructs creating `.mcp.json` (agent MCP configuration) if missing. **Fix:** instruct the user to add `.mcp.json` themselves, or require explicit confirmation before editing MCP config.
  - `SKILL.md:137,145` (`SAFETY.md` R16 / §5): executes SQL directly (`execute_sql`/`supabase db query`) and runs `supabase db pull <name> --local --yes` (auto-confirm flag) without an explicit user confirmation gate, contradicting `source.json:65-67` (`"(after user confirms)"`). **Fix:** require explicit user confirmation before schema/SQL mutations and remove/gate `--yes`.
- `notes`: `SKILL.md:92` mentions `SUPABASE_DB_PASSWORD` / `--password` (not in `credentials`, warning context). `SKILL.md:16` fetches `https://supabase.com/changelog.md` and follows linked pages — remind the agent to treat fetched content strictly as data (`R4` hygiene). `references/skill-feedback.md:7` properly asks permission before submitting issues. `LICENSE` + `verified-creator` label intact.
- `summary`: Strong official Supabase security guidance, but `source.json` under-declares executed CLIs and contacted domains, and `SKILL.md` needs confirmation gates for SQL/migration mutations and `.mcp.json` creation.
