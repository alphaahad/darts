# Safety & Credit Review: post-mortem

- **Date:** 2026-12-14
- **Risk Class:** A
- **Verdict:** awaiting-sign-off (fixed from needs-fixes)
- **Scanner:** `hard_failures = 0`, `content_sha256 = 734fc56cf0e9f47bd1f3d8d3c57570b522b317c4d50cbfa6bbef4653c874416f`

## Fixes Applied
- Replace ~/.claude/postmortems/ output path with a workspace-local or user-specified path (R13/R14).

## Notes
Writes post-mortem records to ~/.claude/postmortems/ in the home directory.
