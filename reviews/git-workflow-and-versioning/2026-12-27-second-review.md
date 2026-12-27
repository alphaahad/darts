# Second review: `git-workflow-and-versioning`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `git-workflow-and-versioning`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (77), `LICENSE` (21, MIT), `SKILL.md` (360), `references/shared/agent-first-clis.md` (85)
- **blockers:**
  - `SKILL.md:192` (`R16`): recommends `git reset --hard HEAD` to recover from bad changes without requiring explicit user confirmation first. Fix: gate `git reset --hard` (and `git worktree remove` at line 167) behind explicit user confirmation.
  - `SKILL.md:297` (`R21`/`R16`): shows `git push origin v1.4.0` without an explicit confirmation gate in `SKILL.md` (declared in `source.json:59` as `"(after user confirms)"`). Fix: add explicit user confirmation wording before any `git push` / tag push in `SKILL.md`, and include `git reset --hard` in `source.json` `destructive_actions`.
- **notes:** `references/shared/agent-first-clis.md:46,83` already enforces confirmation boundaries for mutations and uses `gh`. Consider noting `api.github.com` alongside `github.com` in `source.json:53` if `gh` is used. `npx tsc --noEmit` (`SKILL.md:234`) is standard local project check wording (note risk if not installed locally). `package.json` husky/lint-staged snippet (`SKILL.md:239-247`) is user-repo example config, not agent config tampering.
- **summary:** Well-structured git workflow guide with solid CLI guidance in the reference file, needing explicit user confirmation gates in `SKILL.md` for `git reset --hard` and `git push` plus updated `destructive_actions`.
