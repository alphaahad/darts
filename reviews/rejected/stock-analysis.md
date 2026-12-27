# Rejected: `stock-analysis`

- **Date:** 2026-12-27
- **Rule:** SAFETY.md R10 (hard failure), plus R5/R6 (reviewer-directed HTML comment)
- **Source:** https://github.com/alirezarezvani/claude-skills @ `40b19f35dbeb989f87fae219f700cbc7af635a61` (path `finance/skills/stock-analysis`); author `alirezarezvani`; licence MIT.
- **Findings:** 4 hard failures — `scripts/ratios.py` (2,690 lines), `scripts/score.py` (2,072 lines), `scripts/verify_data.py` (1,663 lines), all over the 1,500-line single-file limit; 8,451 total code lines against the 5,000-line total limit. `references/sectors/holdco-assetmgr.md` also contains an `auditor:ignore-line` HTML comment addressed to a scanner/reviewer (R5/R6).
- **Reason:** splitting the three oversized files cannot bring total code under 5,000 lines without rewriting or deleting reviewed logic, so the skill cannot be made compliant by a routine fix. Rejected and delisted with its rejection record retained.
