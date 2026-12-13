# Review Checklist — `nextflow`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Scanner:** `scripts/scan_skill.py` (`hard_failures`: 0, findings: 6)
- **Summary:** Nextflow/nf-core instructions-only skill; needs R24 removal and replacing runtime curl+bash installer with pinned install.
- **Fixes applied:**
  - Remove unasked R24 'Citing Scientific Agent Skills' block from SKILL.md (lines 207-222).
  - Replace 'curl -fsSL https://get.nextflow.io -o install-nextflow.sh' + 'bash < install-nextflow.sh' in SKILL.md:44-46 with pinned package/release installation (R11).
