# Safety Review Checklist: `mdr-745-specialist`

- **Date:** 2026-12-14
- **Risk Class:** A
- **Status:** awaiting-sign-off
- **Upstream:** `alirezarezvani/claude-skills` (`ra-qm-team/skills/mdr-745-specialist` @ `40b19f35dbeb989f87fae219f700cbc7af635a61`)
- **License:** MIT
- **Scanner:** `files=7`, `code_files=1`, `code_lines=511`, `hard_failures=0`
- **content_sha256:** `de9d561a2b3f604a23a2ab66c347364f3d9cb63b6b6fca72b8ce8ac7aeb87cb2`

## Fixes Applied

- Add explicit R23 legal/regulatory/medical disclaimer to SKILL.md (not legal, regulatory, or medical advice; consult qualified regulatory/clinical professionals and your Notified Body)

## Verification

- `python -I scripts/scan_skill.py skills/mdr-745-specialist --json` passed with `hard_failures == 0`.
- `CHANGES.md` and `LICENSE` present in `skills/mdr-745-specialist/`.
