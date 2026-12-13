# Changes from the original

**Skill:** `accessibility-pass`
**Original:** https://github.com/microsoft/cat-agent-skills/tree/8ae0d398403a7dc41b15773a2c93f48586297df6/submissions/accessibility-pass @ `8ae0d398403a7dc41b15773a2c93f48586297df6`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `scripts/a11y_check.py` | Confined input file paths so any path resolving (after following symlinks) outside the current working folder is refused before opening | Sandbox testing showed scripts could read arbitrary paths outside the working folder (SAFETY.md checklist C) | not yet |
