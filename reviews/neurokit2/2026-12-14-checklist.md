# Review Checklist — `neurokit2`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** B
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 3)
- **Summary:** Local physiological signal-processing scripts with strong non-diagnosis boundary; needs R24 removal and explicit R23 clinician-consultation instruction.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 343-358).
  - Add explicit R23 instruction telling the agent to state when a qualified clinician/healthcare professional should be consulted.
