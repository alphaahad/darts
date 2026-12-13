# Review Checklist — `paperclip`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 8)
- **Summary:** GXL Paperclip CLI/SDK guide; needs fixes for R24, R13 (.env sourcing), R11 (curl|bash and unpinned wheel), and R21 confirmation.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 220-235).
  - Remove '. ./.env' sourcing instructions in SKILL.md:45-48 and references/installation.md:74-76 (R13).
  - Remove 'curl -fsSL https://paperclip.gxl.ai/install.sh | bash' and unpinned wheel URLs in references/installation.md and references/python-sdk.md (R11).
  - Require explicit user confirmation before uploads, repo commits, or routine state changes (R21).
