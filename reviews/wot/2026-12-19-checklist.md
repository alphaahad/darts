# Review checklist: `wot`

- **Skill:** Web of Trust (`wot`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/aibtcdev/skills @ `d2007786b0d6b2b01e59bf32451f5a1cd2c240f3` (path `wot`, retrieved 2026-12-19)
- **Content SHA-256:** `baebdb21de7d0a690aa2b72438378c3a98f74dc564854f536395820b4e3b4c57` (from the automated scan)
- **Licence:** none found
- **Risk class:** A (would be C if licensed - it drives external WoT APIs)
- **Verdict:** Dropped - no licence

## Reason

No licence file in the skill folder, and the repository root has no licence either (GitHub's licence API returns 404 and the root listing has no LICENSE). With no licence all rights are reserved (CREDITS.md §2): the skill may be linked to but not hosted. Nothing was copied into `skills/`.

## Files read in full

| File | Size | Read |
|---|---|---|
| `AGENT.md` | 6562 bytes | yes |
| `SKILL.md` | 7964 bytes | yes |

## Automated scan

- Hard failures: 0; findings: 0. Domains in text: maximumsats.com, wot.klabo.world.

## Notes

The content is instruction-only (Nostr web-of-trust lookups against two named APIs, free tier plus L402 paid fallback, wallet-derived pubkey). It would need a Class C review with declared network domains and credential handling if a licence were added. No hidden content or reviewer-directed text was found.
