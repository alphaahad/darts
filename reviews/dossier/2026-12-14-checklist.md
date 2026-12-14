# Safety Review Checklist: `dossier`

- **Date:** 2026-12-14
- **Risk Class:** B
- **Status:** awaiting-sign-off
- **Upstream:** `alirezarezvani/claude-skills` (`research/dossier/skills/dossier` @ `40b19f35dbeb989f87fae219f700cbc7af635a61`)
- **License:** MIT
- **Scanner:** `files=9`, `code_files=3`, `code_lines=771`, `hard_failures=0`
- **content_sha256:** `438168cb78631c39598b70d4fed69ae64b399bfb28f9d5398ef3e7e9b3794cb1`

## Fixes Applied

- R13/path-confinement: Replace Path.home() / '.dossier_sessions' with a workspace-local or configurable session directory in citation_tracker.py and disconfirming_evidence_balance.py, and validate --session names to prevent path traversal.

## Verification

- `python -I scripts/scan_skill.py skills/dossier --json` passed with `hard_failures == 0`.
- `CHANGES.md` and `LICENSE` present in `skills/dossier/`.
