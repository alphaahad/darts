# Changes from the original

**Skill:** `scribe`
**Original:** https://github.com/anthropics/knowledge-work-plugins/tree/fb4cd93669dab82a1ad8528e5abf5337f8db5918/partner-built/zoom-plugin/skills/scribe
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | Replaced dangling links outside this skill folder with plain text: `../rtms/SKILL.md`, `../rest-api/SKILL.md`, `../webhooks/SKILL.md`, `../general/SKILL.md` | SAFETY.md R9 (no references to files outside the skill) | Not yet |
| 2026-12-27 | `examples/batch-webhook-pipeline.md`, `source.json` | Switched example curl bearer header to stdin config using `ZOOM_ACCESS_TOKEN`; capped declared credentials | SAFETY.md §5, R13 | not yet |

Each changed file also starts with a notice like:

```
Modified by Darts, 2026-12-19: <short description>. Original: https://github.com/anthropics/knowledge-work-plugins/tree/fb4cd93669dab82a1ad8528e5abf5337f8db5918/partner-built/zoom-plugin/skills/scribe
```
