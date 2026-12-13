# Review record: lab-hardware-cad

Standard: SAFETY.md v1.2. Risk class: B. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied and verified with `scripts/scan_skill.py` on 2026-12-14; `hard_failures == 0`).

## Fixes applied
- Pinned matplotlib==3.9.2 in SKILL.md, scripts/_common.py, and scripts/snapshot.py (R11), and removed R24 citation block.

## Limits of this review
- Class B/C: sandbox run (`scripts/sandbox_run.py`) is pending before human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run.
- `content_sha256` (`44c78f1c333c263a8b149a5ec448c68468fefbdb620768025291ea31f73c2270`) is the scanner hash of the prepared `skills/lab-hardware-cad` folder after fixes.
