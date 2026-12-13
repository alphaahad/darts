# Review record: matplotlib

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied and verified with `scripts/scan_skill.py` on 2026-12-14; `hard_failures == 0`).

## Fixes applied
- Pinned numpy==2.1.3, scipy==1.14.1, and ipympl==0.9.4 in SKILL.md install/run commands (R11) and removed R24 citation block.

## Limits of this review
- Class B/C: sandbox run (`scripts/sandbox_run.py`) is pending before human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run.
- `content_sha256` (`9c1f3c28353c139289377c2096250397acaa60bd78548535c8c39d04830e8f32`) is the scanner hash of the prepared `skills/matplotlib` folder after fixes.
