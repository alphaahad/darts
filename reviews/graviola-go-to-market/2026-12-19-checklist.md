# Review checklist: `graviola-go-to-market`

- **Skill:** Graviola Go-to-Market (`graviola-go-to-market`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/heuv-technologies/graviola-skills @ `35130e898988eb05fdb024b553a8bf12ecaaeb36` (path `plugins/graviola/skills/graviola-go-to-market`, retrieved 2026-12-19)
- **Licence:** none found
- **Risk class:** A (would be C if licensed - it drives the Graviola connector and can schedule email)
- **Verdict:** Dropped - no licence

## Reason

No licence file in the skill folder, and the repository root has no licence either (GitHub's licence API returns 404; the root listing has only README.md and plugins/). With no licence all rights are reserved (CREDITS.md §2): link only, never host. Nothing was copied into `skills/`.

## Files read in full

| File | Size | Read |
|---|---|---|
| `SKILL.md` | 2681 bytes | yes |

## Automated scan

- Hard failures: 0; findings: 0. No domains.

## Notes

Instruction-only GTM workflow (ICP hypothesis, account prioritisation, buyer search, previewed outreach, explicit approval before scheduling email). It handles prospect personal data through the Graviola connector, so a licensed version would need a Class C review with declared domains and careful data-handling justification. No hidden content or reviewer-directed text was found.
