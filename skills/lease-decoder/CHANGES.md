# Changes from the original

**Skill:** `lease-decoder`
**Original:** https://github.com/mohitagw15856/pm-claude-skills/tree/17867dca4d3890e53421334fc7abd6b838970a99/plugins/pm-decoders/skills/lease-decoder
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed the author's 'run in browser' link | Promotional link, kept out of agent context (R24 hygiene) | Not yet |
| 2026-12-12 | `SKILL.md` | Made the pointer to the sibling `car-lease-decoder` skill conditional | Sibling skill may not be in the collection | Not yet |
| 2026-12-12 | `SKILL.md` | Added a line telling the agent to point the user to a tenant organisation, legal aid or a lawyer for eviction, court papers, large sums or fixed deadlines | SAFETY.md R23 (regulated field: legal) | Not yet |
| 2026-12-12 | `references/worked-example.md` | Removed the claims that the rent and deposit are "market-normal" and "mid-market"; added an Assumptions and gaps block | No market data was given, so the example taught asserting rates the agent cannot know; it also broke SKILL.md's own rule that every output ends with Assumptions and gaps | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
