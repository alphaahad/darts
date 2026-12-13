# Review Checklist — `networkx`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 3)
- **Summary:** Instructions-only NetworkX 3.7 guide; needs R24 removal and pinning/removal of unpinned optional install comment.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 461-476).
  - Pin or remove unpinned '# uv pip install geopandas momepy' in references/io.md:396 (R11).
