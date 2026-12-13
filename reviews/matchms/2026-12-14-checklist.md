# Review record: matchms

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied and verified with `scripts/scan_skill.py` on 2026-12-14; `hard_failures == 0`).

## Fixes applied
- Removed R24 citation block and removed unpinned matchms[chemistry] install example in references/migration.md (R11).

## Limits of this review
- Class B/C: sandbox run (`scripts/sandbox_run.py`) is pending before human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run.
- `content_sha256` (`259b1f0330d26d66a84f6c2275ad71564fb2dae1bd00c9292c1e298a75c7e90c`) is the scanner hash of the prepared `skills/matchms` folder after fixes.
