# Safety Review Checklist: `patent`

- **Date:** 2026-12-14
- **Risk Class:** B
- **Status:** awaiting-sign-off
- **Upstream:** `alirezarezvani/claude-skills` (`research/patent/skills/patent` @ `40b19f35dbeb989f87fae219f700cbc7af635a61`)
- **License:** MIT
- **Scanner:** `files=9`, `code_files=3`, `code_lines=765`, `hard_failures=0`
- **content_sha256:** `a7de6beb6844dd7ca1acc06d918371903b405cc378dad9883a46cff417683571`

## Fixes Applied

- R13/path-confinement: Replace Path.home() / '.patent_sessions' with a workspace-local or configurable session directory in citation_tracker.py, and validate --session names to prevent path traversal.

## Verification

- `python -I scripts/scan_skill.py skills/patent --json` passed with `hard_failures == 0`.
- `CHANGES.md` and `LICENSE` present in `skills/patent/`.
