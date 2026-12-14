# Safety Review Checklist: `grants`

- **Date:** 2026-12-14
- **Risk Class:** B
- **Status:** awaiting-sign-off
- **Upstream:** `alirezarezvani/claude-skills` (`research/grants/skills/grants` @ `40b19f35dbeb989f87fae219f700cbc7af635a61`)
- **License:** MIT
- **Scanner:** `files=9`, `code_files=3`, `code_lines=623`, `hard_failures=0`
- **content_sha256:** `90e725845053c608845933e820be43980ec989953c11cb021421c3ed85d1506d`

## Fixes Applied

- R13/path-confinement: Replace Path.home() / '.grants_sessions' with a workspace-local or configurable session directory in citation_tracker.py, and validate --session names to prevent path traversal.

## Verification

- `python -I scripts/scan_skill.py skills/grants --json` passed with `hard_failures == 0`.
- `CHANGES.md` and `LICENSE` present in `skills/grants/`.
