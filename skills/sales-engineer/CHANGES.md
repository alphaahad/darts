# Changes from the original

**Skill:** `sales-engineer`
**Original:** https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/business-growth/skills/sales-engineer @ `40b19f35dbeb989f87fae219f700cbc7af635a61`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `scripts/poc_planner.py`, `scripts/competitive_matrix_builder.py`, `scripts/rfp_response_analyzer.py` | Confined input file paths so any path resolving (after following symlinks) outside the current working folder is refused before opening | Sandbox testing showed scripts could read arbitrary paths outside the working folder (SAFETY.md checklist C) | not yet |
