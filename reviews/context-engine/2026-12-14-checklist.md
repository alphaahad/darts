# Safety & Quality Review Checklist: `context-engine`

- **Date:** 2026-12-14
- **Risk Class:** B
- **Scanner:** `scan_skill.py` (`hard_failures: 0`, `content_sha256: c64c6525a88e4a339f2fff2298741d08415419152e4026c7cb8ee647148607a5`)
- **Status:** `awaiting-sign-off`

## Fixes Applied

- [x] Change ~/.claude/company-context.md path to a project-local or user-specified path (avoid ~/.claude/ home-dir/agent-config writes per R13/R14).
