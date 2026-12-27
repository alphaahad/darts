# Changes from the original

**Skill:** `tamarind`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/tamarind
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | "For REST examples install `requests` in the execution environment" → "use `requests` from your environment's lockfile (install an exact pinned version)" | SAFETY.md R11: no install of an unpinned package | Not yet |
| 2026-12-19 | `SKILL.md` | Added a short "Research use only" boundary: not medical or clinical advice; validate experimentally and consult a qualified structural biologist, chemist or clinician before clinical, regulatory or safety use | SAFETY.md R23 (health is a regulated market) | Not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Added explicit confirmation gates before billable job/batch/pipeline submits and stop/delete actions; updated `destructive_actions` | SAFETY.md R16, R21, §5 | not yet |

Each changed file also starts with a notice like:

```
Modified by Darts, 2026-12-19: <short description>. Original: https://github.com/K-Dense-AI/scientific-agent-skills/tree/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/tamarind
```
