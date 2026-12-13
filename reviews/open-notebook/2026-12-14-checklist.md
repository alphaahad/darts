# Review Checklist — `open-notebook`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 1)
- **Summary:** Self-hosted Open Notebook REST client; needs R24 removal and pinning of requests in uv run command.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 197-212).
  - Pin requests in SKILL.md:90 ('uv run --isolated --with requests==...') (R11).
