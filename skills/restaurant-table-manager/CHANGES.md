# Changes from the original

**Skill:** `restaurant-table-manager`
**Original:** https://github.com/cosmicstack-labs/mercury-agent-skills/tree/30392fbf6be2c6621bbd9577916ceb06bb39076f/categories/shop-restaurant/table-manager
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Corrected the Theoretical Max Revenue formula (dropped the extra x Hours) and the '$350 per 10 minutes' claim to the worked figure (about $750 theoretical) | The original overstated revenue and contradicted its own example | Not yet |
| 2026-12-12 | `SKILL.md` | Replaced the '1.5x average turn time' booking rule with per-table spacing (turn time plus a buffer) | The original rule was wrong if applied to the whole restaurant | Not yet |
| 2026-12-12 | `SKILL.md` | Labelled example numbers as illustrative; added 'use only the user's figures'; corrected '20% fewer covers' to about 17%; softened the '#1 seat-waste' claim and the $500+ and $14,000/month figures | Avoid presenting invented figures as the user's data (R19) | Not yet |
| 2026-12-12 | `SKILL.md` | Added 'draft messages only, confirm each SMS before sending' and 'never collect card numbers'; reworded the description and trigger table to say it is advisory with no storage | R21 confirmation; description matched to behaviour | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none).
