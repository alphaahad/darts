# Review Checklist — `pacsomatic`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 0)
- **Summary:** Well-gated nf-core/pacsomatic Nextflow launcher with dry-run default and no R24; needs explicit R23 professional-consultation instruction.
- **Fixes applied:**
  - Add explicit R23 instruction telling the agent to state this is a research pipeline only and when a qualified clinician/geneticist should be consulted.
