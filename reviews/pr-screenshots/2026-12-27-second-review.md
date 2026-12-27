# Second review: `pr-screenshots`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `pr-screenshots`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (190; lines 1–40 + tail verified Apache-2.0), `SKILL.md` (124), `source.json` (78), `SPEC.md` (35)
- **blockers:**
  - `SKILL.md:103-106,120-124` + `source.json:60-62` (`R16` / `R21`): `source.json` declares `destructive_actions: ["edit the PR body or upload screenshots via gh (after user confirms)"]`, yet Step 5 runs `gh pr edit --attach` (irreversible uploads; lines 117–118 note removing links does not delete uploaded files) without confirmation, and Step 6 explicitly instructs **"update the body without waiting to be asked"**. **Fix:** Add explicit user confirmation before uploading screenshots with `--attach` and before editing PR bodies in both Steps 5 and 6.
- **notes:**
  - `source.json:48` declares `executes_code: false` while running `gh` CLI (and pixel-diff tool).
  - `source.json:37` has scraped Apache-2.0 clause text as `copyright`.
  - Step 3 (`SKILL.md:35-44`) has strong PII redaction and credential-leak audit guidance.
- **summary:** Well-designed UI screenshot QA skill with solid redaction rules, but violates its own `source.json` confirmation requirement and `R16`/`R21` by uploading images irreversibly and instructing auto-updates `"without waiting to be asked"`.
