# Safety & Quality Review Checklist: `cs-onboard`

- **Date:** 2026-12-14
- **Risk Class:** B
- **Scanner:** `scan_skill.py` (`hard_failures: 0`, `content_sha256: 05b3c5574c58176355d0e18a2e0577d19059dea05ea00ae7bc5321b70124be75`)
- **Status:** `awaiting-sign-off`

## Fixes Applied

- [x] Change ~/.claude/company-context.md path to a project-local or user-specified path (avoid ~/.claude/ home-dir/agent-config writes per R13/R14).
