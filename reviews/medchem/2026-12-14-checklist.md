# Review record: medchem

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied and verified with `scripts/scan_skill.py` on 2026-12-14; `hard_failures == 0`).

## Fixes applied
- Added R23 computational-triage boundary, pinned package versions in scripts/filter_molecules.py (R11), and removed R24 citation block.

## Limits of this review
- Class B/C: sandbox run (`scripts/sandbox_run.py`) is pending before human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run.
- `content_sha256` (`6520b0e7e301d4599ada16d5cb1dfa1cd622bcddb1e00f1180da23310f5ff90b`) is the scanner hash of the prepared `skills/medchem` folder after fixes.
