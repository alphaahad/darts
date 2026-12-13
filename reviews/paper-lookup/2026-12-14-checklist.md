# Review Checklist — `paper-lookup`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 9)
- **Summary:** Stdlib scholarly API lookup skill across 18 public APIs; needs R24 removal and R13 .env-read removal.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 301-316).
  - Remove instruction in SKILL.md:138 to read API keys from .env in the working directory (use named env vars only) (R13).
