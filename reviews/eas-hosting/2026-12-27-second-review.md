# Second review: `eas-hosting`

- Reviewer: independent AI second review (`research` subagent, Chunk 3, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### 11. `eas-hosting`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (80 lines), `SKILL.md` (428 lines), `CHANGES.md` (18 lines), `LICENSE` (21 lines), `agents/openai.yaml` (4 lines)
- **blockers:**
  - `SKILL.md:250` (`SAFETY.md` `R13`, inline CLI secret): `npx --no eas-cli env:create --name OPENAI_API_KEY --value sk-xxx --environment production` passes a secret inline as a CLI argument (exposed in shell history / process listings). **Fix:** Instruct using interactive prompt, stdin/env, or the Expo dashboard instead of inline `--value`.
  - `source.json:50` (`SAFETY.md` §5): `capabilities.executes_code` is `false`, but `SKILL.md:14,209,217-218,226,235-250` instructs running `npx` (`expo`, `eas-cli`) and `curl`. **Fix:** Set `capabilities.executes_code` to `["npx", "curl"]`.
  - `SKILL.md:9,238` vs `source.json:63` (`SAFETY.md` `R16`/`R21`): `SKILL.md:9` requires confirmation only before `deploy --prod` or `env:create`, omitting preview `npx --no eas-cli deploy` (line 238), which also publishes to an external URL and uses account quota (`source.json:63` covers all deploys). **Fix:** Extend `SKILL.md:9` to require confirmation before all `eas-cli deploy` (preview and prod), `env:create`, and custom domain changes.
- **notes:**
  - `npx --no` properly prevents `R11` downloads; paid-service disclosure (`SKILL.md:12`) and gated `feedback` command (`SKILL.md:426-428`) are good.
  - `SKILL.md:175` CORS snippet pairs `*` with `Authorization`; `SKILL.md:409` interpolates `city` without `encodeURIComponent`.
  - `SKILL.md:7` says "Modified by Skilling" (former repo name) and `CHANGES.md:4` duplicates the commit SHA.
- **summary:** Helpful official Expo hosting skill with `npx --no` hardening, blocked by an inline CLI secret example, `executes_code: false` mismatch, and unconfirmed preview deploys.
