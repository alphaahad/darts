# Safety & Credit Review: onboard

- **Date:** 2026-12-14
- **Risk Class:** A
- **Verdict:** awaiting-sign-off (fixed from needs-fixes)
- **Scanner:** `hard_failures = 0`, `content_sha256 = 45913dc93339f5c84a4947eb59ab7f16aee88d2ee4807ecdc325a527476d1e5c`

## Fixes Applied
- Replace ~/.claude/company-context.md and ~/company-vault/ paths with workspace-local or user-specified paths (R13/R14).

## Notes
Writes company context to ~/.claude/company-context.md in the home directory.
