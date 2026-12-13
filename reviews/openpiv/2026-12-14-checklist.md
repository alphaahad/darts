# Review Checklist — `openpiv`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** B
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 2)
- **Summary:** Local fluid-flow PIV analysis skill with no R24 block; only needs removal of unpinned install examples.
- **Fixes applied:**
  - Remove unpinned 'uv pip install openpiv' in SKILL.md lines 5 and 38 (keep pinned openpiv==0.26.1) (R11).
