# Review Checklist — `sred-work-summary`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/sred-work-summary --json` — `hard_failures: 0`, soft notes: none
- **Summary:** Work summary collector for SR&ED has hardcoded getsentry org restriction and needs an R23 tax-advisor note.

## Fixes applied
- Applied: Remove or generalize hardcoded 'getsentry' GitHub org restriction in SKILL.md:44 and internal Sentry Notion example URL in SKILL.md:140
- Applied: Add R23 note to consult a qualified tax/SR&ED professional when using the summary for SR&ED tax claims

See `skills/sred-work-summary/CHANGES.md` for full change log.
