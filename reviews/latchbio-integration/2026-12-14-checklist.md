# Review record: latchbio-integration

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied and verified with `scripts/scan_skill.py` on 2026-12-14; `hard_failures == 0`).

## Fixes applied
- Added R23 instruction to consult a qualified professional for clinical or diagnostic bioinformatics use and removed R24 citation block.

## Limits of this review
- Class B/C: sandbox run (`scripts/sandbox_run.py`) is pending before human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run.
- `content_sha256` (`38e7683b2da7d1059ba2ec1c4f8c5f03e91bb38abc32bc5018827afaa8b99859`) is the scanner hash of the prepared `skills/latchbio-integration` folder after fixes.
