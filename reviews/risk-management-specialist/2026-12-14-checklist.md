# Safety Review Checklist: `risk-management-specialist`

- **Date:** 2026-12-14
- **Risk Class:** B
- **Status:** awaiting-sign-off
- **Upstream:** `alirezarezvani/claude-skills` (`ra-qm-team/skills/risk-management-specialist` @ `40b19f35dbeb989f87fae219f700cbc7af635a61`)
- **License:** MIT
- **Scanner:** `files=8`, `code_files=2`, `code_lines=865`, `hard_failures=0`
- **content_sha256:** `69916c9bef4ecc2b015d427e1476cdc9c053417e73f6f4d8a43f6312628e513c`

## Fixes Applied

- Add R23 regulatory/safety decision-support disclaimer in SKILL.md stating outputs are decision support and must be reviewed and approved by qualified risk management/regulatory personnel.

## Verification

- `python -I scripts/scan_skill.py skills/risk-management-specialist --json` passed with `hard_failures == 0`.
- `CHANGES.md` and `LICENSE` present in `skills/risk-management-specialist/`.
