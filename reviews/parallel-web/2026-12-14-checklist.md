# Review Checklist — `parallel-web`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 2)
- **Summary:** Parallel CLI web-search/research skill; needs R24 removal, R13/R11 cleanup, and explicit confirmation for persistent monitors.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 143-158).
  - Remove '.env' inspection mention in SKILL.md:117 (R13) and unpinned 'uv tool upgrade parallel-web-tools' in SKILL.md:102 (R11).
  - Require explicit user confirmation before creating recurring monitors (R21).
