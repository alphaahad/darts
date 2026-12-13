# Review Checklist — `sred-project-organizer`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/sred-project-organizer --json` — `hard_failures: 0`, soft notes: none
- **Summary:** Regulated tax-claim preparation skill (CRA SR&ED) missing required R23 professional-consultation disclaimer.

## Fixes applied
- Applied: Add R23 instruction telling the agent to state that outputs are draft documentation and a qualified tax/SR&ED professional should be consulted before submitting a CRA claim
- Applied: Generalize Sentry-specific wording in references/project-template.md:24

See `skills/sred-project-organizer/CHANGES.md` for full change log.
