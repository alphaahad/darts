# Changes from the original

**Skill:** `energy-auditor-diagnostics`
**Original:** https://github.com/wonsukchoi/domain-experts/tree/c05cb15e1bac9f2e5496074f4762357d92b3b3de/roles/energy-auditor
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md`, `references/playbook.md`, `references/red-flags.md`, `references/vocabulary.md` | Corrected the IECC 4.0 CFM25 per 100 ft2 figure (a total-duct-leakage limit, here only a rule of thumb for leakage to outside); added that combustion-zone pressure limits depend on appliance and venting type and that spillage and CO results decide the call | Factual accuracy; the original could under-call a combustion-safety hazard (SAFETY.md R19) | Not yet |
| 2026-12-12 | `SKILL.md`, `references/playbook.md` | Made combustion-safety guidance consistent: below -5 Pa with spillage the appliance fails as tested, occupant notified, red-tag rules followed, air sealing excluded until retest; added "notify occupant, confirm CO alarm, follow red-tag rules" to the worked example and the playbook note; changed two "single most common" claims to "a common" | Resolve a contradiction between the heuristic and the worked example; remove unsourced superlatives | Not yet |
| 2026-12-12 | `source.json` | Description now states the US programs and standards covered | Region-specific rules should not read as universal | n/a |
| 2026-12-12 | folder | Renamed from `energy-auditor` to `energy-auditor-diagnostics` (frontmatter `name: energy-auditor` kept) | Skilling id convention | n/a |
| 2026-12-12 | `LICENSE` | Added, copied from the upstream repository root | Licence text must travel with the skill | n/a |

Each changed file also starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
