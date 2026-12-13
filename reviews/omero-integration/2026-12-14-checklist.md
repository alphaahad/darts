# Review Checklist — `omero-integration`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 11)
- **Summary:** Well-structured OMERO client skill with dry-run defaults, no .env loading, and explicit write gates; only needs R24 removal.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 237-252).
