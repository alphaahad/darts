# Second review: `pr-review-expert`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `pr-review-expert`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (397), `source.json` (76)
- **blockers:**
  - `SKILL.md:263-269` + `source.json:55-57` (§5 / `R13`): Instructs using `LINEAR_API_KEY` env var (in addition to `JIRA_API_TOKEN`), but `source.json` only declares `credentials: ["JIRA_API_TOKEN"]`. (Passing secrets via `curl -s -K -` stdin heredoc is good practice.) **Fix:** Add `"LINEAR_API_KEY"` to `source.json` `credentials`.
  - `SKILL.md:60,75,88,173-174` + `source.json:45-54` (§5): `source.json` declares `executes_code: false` and `filesystem.write: "working-folder"`, yet `SKILL.md` runs `gh`, `glab`, `curl`, `jq`, `grep`, `npm test`, `pytest`, writes diffs to `/tmp/pr-$PR.diff`, and supports GitLab MRs (host not listed in `network`). **Fix:** Update `executes_code` to `["bash"]`, note `/tmp` write path (or write to working folder), and add GitLab host / clarify user-configured host.
- **notes:**
  - `SKILL.md:272-275` suggests storing a Jira token in plaintext `~/.netrc` (`chmod 600`) — note as weaker alternative to env var.
  - Read-only review workflow (no remote writes).
- **summary:** Thorough read-only PR/MR code-review skill with good stdin-heredoc secret handling for curl, but `source.json` omits `LINEAR_API_KEY`, CLI execution, `/tmp` writes, and GitLab host support.
