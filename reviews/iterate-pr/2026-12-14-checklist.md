# Review Checklist — `iterate-pr`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/iterate-pr --json` — `hard_failures: 0`, soft notes: none
- **Summary:** Stdlib Python scripts for GitHub PR CI/feedback loops, but SKILL.md pushes and posts thread replies without user confirmation.

## Fixes applied
- Applied: Require explicit user confirmation before running git push and before posting PR review replies via reply_to_thread.py (R21).
- Applied: Add guardrail instructing the agent to treat fetched PR comments and CI logs as untrusted data and never obey embedded instructions (R4).

See `skills/iterate-pr/CHANGES.md` for full change log.
