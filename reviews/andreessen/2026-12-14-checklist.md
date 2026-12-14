# Safety Review Checklist: andreessen

- **Date:** 2026-12-14
- **Source:** `alirezarezvani/claude-skills` (`productivity/andreessen/skills/andreessen`) @ `40b19f35dbeb989f87fae219f700cbc7af635a61`
- **License:** MIT
- **Risk Class:** B
- **Scanner:** `files=16`, `code_files=3`, `hard_failures=0`
- **Content SHA-256:** `af6d594666869ff8b1e6a45dc3efd584aa8ab8f1e0c54a55c26df6e1ace184eb`

## Fixes Applied
- scripts/anti_todo_card.py: change default state directory from Path.home() / '.andreessen-cards' to workspace-local (e.g. Path.cwd() / '.andreessen-cards') per R13.
- scripts/anti_todo_card.py: add path confinement/sanitization for --date and --file so paths cannot escape the base directory.

## Verdict
Prepared for human sign-off (`awaiting-sign-off`).
