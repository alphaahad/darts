# Changes from the original

**Skill:** `incident-commander`
**Original:** https://github.com/alirezarezvani/claude-skills/tree/40b19f35dbeb989f87fae219f700cbc7af635a61/engineering-team/skills/incident-commander @ `40b19f35dbeb989f87fae219f700cbc7af635a61`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-27 | `scripts/pir_generator.py` | Moved RCA framework, PIR template and reference-data loaders into a sibling module | SAFETY.md R10 (>1,500 lines per script); no behaviour change | Not yet |
| 2026-12-27 | `scripts/pir_reference_data.py` | New module holding the `PIRReferenceDataMixin` loaders moved from `pir_generator.py` | SAFETY.md R10 (>1,500 lines per script); no behaviour change | Not yet |
