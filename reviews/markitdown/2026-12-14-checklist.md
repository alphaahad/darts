# Review record: markitdown

Standard: SAFETY.md v1.2. Risk class: C. Date: 2026-12-14.

## Outcome
AWAITING HUMAN SIGN-OFF (first-pass fixes applied and verified with `scripts/scan_skill.py` on 2026-12-14; `hard_failures == 0`).

## Fixes applied
- Removed R24 citation block, removed unpinned install examples in references/migration.md, and formatted multiline pinned uv pip install commands onto single lines (R11).

## Limits of this review
- Class B/C: sandbox run (`scripts/sandbox_run.py`) is pending before human sign-off.
- No agent-behaviour tests (SAFETY.md section 10) were run.
- `content_sha256` (`ef72f7e6a802a9b42aff9be08481ec73d0f1395a2a08519dab78faa9b5aeda5e`) is the scanner hash of the prepared `skills/markitdown` folder after fixes.
