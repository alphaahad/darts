# Safety & Quality Review Checklist: `decision-logger`

- **Date:** 2026-12-14
- **Risk Class:** B
- **Scanner:** `scan_skill.py` (`hard_failures: 0`, `content_sha256: 4ffca5ef400306b9badc4eca3d2a86535da5d5d4da39e180f68a9f05d3b72dfc`)
- **Status:** `awaiting-sign-off`

## Fixes Applied

- [x] Change ~/.claude/decisions/ paths to a project-local or user-specified path (avoid ~/.claude/ home-dir/agent-config writes per R13/R14) and add path confinement check to --file in scripts/decision_tracker.py.
