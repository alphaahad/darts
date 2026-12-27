# Second review: `expo-migrate-module`

- Reviewer: independent AI second review (`research` subagent, Chunk 3, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### 15. `expo-migrate-module`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (78 lines), `SKILL.md` (124 lines), `LICENSE` (21 lines), `agents/openai.yaml` (4 lines), `references/compatibility.md` (206 lines), `references/example.md` (213 lines), `references/migration-map.md` (539 lines)
- **blockers:**
  - `source.json:49` (`SAFETY.md` §5): `capabilities.executes_code` is `false`, but `SKILL.md:13,88,101` and `references/compatibility.md:12,18-19,35,162-169,184-188,200` instruct running `npm ls expo`, `npx --no-install expo-modules swift:check/swift:expand`, `node -e "..." scanModules`, `find`, `grep`, and `gh issue create --repo expo/expo`. **Fix:** Set `capabilities.executes_code` to include the invoked CLIs/interpreters (e.g., `["npx", "node", "npm", "gh"]`).
- **notes:**
  - `SKILL.md:88` properly gates `gh issue create --repo expo/expo` behind explicit user confirmation (`R16`/`R21`); note Darts' sibling-skill convention (e.g., `durable-objects`) prefers giving the user a pre-filled issue URL instead of using their `gh` login.
  - `references/compatibility.md:162-169` calls `require(dir)[process.argv[1]](['ios'])` resolved from `process.cwd()`'s `node_modules` (expected for a user's project repo; no shell injection).
  - `source.json:4` description is truncated (`Use when converting...`).
  - `--no-install` properly prevents `R11` runtime downloads; `feedback` (`SKILL.md:122-124`) requires user agreement.
- **summary:** High-quality, safety-aware Swift migration guide using `--no-install` and confirmed issue creation; needs `capabilities.executes_code` updated to match instructed commands.
