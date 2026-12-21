# Review Checklist — `pr-writer`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/pr-writer --json` — `hard_failures: 0`, soft notes: R11 (shell-pattern)
- **Summary:** PR title/body authoring guide that permits unrequested PR edits via gh api PATCH and uses unpinned npx in EVAL.md.

## Fixes applied
- Applied: Require explicit user confirmation before creating or updating a GitHub PR via gh pr create or gh api -X PATCH, especially on unrequested refreshes (R21).
- Applied: Pin or remove unpinned npx @netlify/axis commands in EVAL.md (R11).

See `skills/pr-writer/CHANGES.md` for full change log.

## Re-grade, 2026-12-21

Re-graded to **Class C** under the 2026-12-21 rule (the agent changes remote state, publishes, or acts with the user's login/credentials through its own tools). Set to `awaiting-sign-off`: Class C needs a sandbox report with network monitoring and a second review before approval.
