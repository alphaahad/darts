# Safety & Credit Review: decide

- **Date:** 2026-12-14
- **Risk Class:** A
- **Verdict:** awaiting-sign-off (fixed from needs-fixes)
- **Scanner:** `hard_failures = 0`, `content_sha256 = cce1a34295b07f241e00d658fcea49969ff8db829c2cdd90cc80c2767b1f337e`

## Fixes Applied
- Replace ~/.claude/decisions/ and ~/company-vault/ paths with workspace-local or user-specified paths (R13/R14).

## Notes
Writes decision records to ~/.claude/decisions/ and ~/company-vault/ in the home directory.
