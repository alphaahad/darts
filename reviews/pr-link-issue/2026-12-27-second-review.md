# Second review: `pr-link-issue`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `pr-link-issue`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (190; lines 1–40 + tail verified Apache-2.0), `SKILL.md` (74), `source.json` (76)
- **blockers:**
  - `SKILL.md:54-61` + `source.json:58-60` (`R16` / `R21`): `source.json` declares `destructive_actions: ["edit the PR description via gh (after user confirms)"]`, yet Step 6 executes `gh pr edit` with **no instruction to ask the user for confirmation first**. **Fix:** Require showing the proposed PR description update and obtaining explicit user confirmation before running `gh pr edit`.
- **notes:**
  - `source.json:47` declares `executes_code: false` while `SKILL.md:20,30,40,57,66` run `gh`, `grep`, `head`, `cat`.
  - `source.json:36` has scraped Apache-2.0 clause text as `copyright` (`"\"Licensor\" shall mean the copyright owner or entity authorized by"`).
- **summary:** Simple 74-line `gh` workflow to append GitHub issue and Linear keys to a PR body, missing the explicit user-confirmation gate promised in `source.json` before `gh pr edit`.
