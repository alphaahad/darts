# Second review: `durable-objects`

- Reviewer: independent AI second review (`research` subagent, Chunk 3, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### 9. `durable-objects`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (79 lines), `SKILL.md` (184 lines), `CHANGES.md` (11 lines), `LICENSE` (202 lines), `references/rules.md` (19 lines), `references/skill-feedback.md` (43 lines), `references/testing.md` (23 lines), `references/workers.md` (309 lines)
- **blockers:**
  - `SKILL.md:14-22`, `references/rules.md:5-17`, `references/testing.md:5-14` & `source.json:55-57` (`SAFETY.md` §5, `R12`): Skill explicitly instructs fetching docs from `https://developers.cloudflare.com/...`, which is missing from `capabilities.network` (only `api.cloudflare.com` is listed). **Fix:** Add `"developers.cloudflare.com"` to `capabilities.network`.
  - `references/workers.md:302` & `source.json:50,62` (`SAFETY.md` §5, `R16`/`R21`): `source.json:62` claims `"wrangler deploy (after user confirms)"`, yet neither `SKILL.md` nor `references/workers.md:297-308` contains an explicit user-confirmation gate for `wrangler deploy` (or `wrangler secret put` / `wrangler d1 execute`). Also `capabilities.executes_code` is `false`. **Fix:** Add explicit confirmation wording in `references/workers.md` (or clarify commands are user-run reference snippets) and declare `wrangler` in `executes_code` if agent-invoked.
- **notes:**
  - `source.json:37` copyright field contains Apache-2.0 text artifact: `"\"Licensor\" shall mean the copyright owner or entity authorized by"`.
  - `CHANGES.md:4` has a broken URL (`https://cloudflare/skills`, missing `github.com/`).
  - `references/workers.md:250` CORS example combines `Access-Control-Allow-Origin: *` with `Authorization` in `Allow-Headers` (note for hardening).
  - `references/skill-feedback.md` cleanly removes `gh issue create` and requires user confirmation/redaction.
- **summary:** Official Cloudflare documentation skill with clean feedback handling, blocked by undeclared `developers.cloudflare.com` fetches and missing confirmation gate / `executes_code` alignment for `wrangler deploy`.
