# Changes from the original

**Skill:** `medical-bill-decoder`
**Original:** https://github.com/mohitagw15856/pm-claude-skills/tree/17867dca4d3890e53421334fc7abd6b838970a99/plugins/pm-decoders/skills/medical-bill-decoder
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed promotional link; stated the US-billing scope; disclaimer now covers medical advice and names who to ask (insurer, state regulator, patient advocate); collections advice changed to 'ask for a written hold'; no invented price ranges | SAFETY.md R23, R24; accuracy | Not yet |
| 2026-12-12 | `references/worked-example.md` | Vaccine-administration line no longer called 'unbundling'; removed the invented '$25-60' price range and the '$1,660-$2,000' outcome range; removed the false claim that bills under review do not go to collections; fixed the inconsistent dollar total; added the US scope and the in-network full-billed-amount flag; aligned the disclaimer | SAFETY.md R19 (invented or wrong facts); the example contradicted the skill's own rules | Not yet |
| 2026-12-12 | `SKILL.md` | Output Format item 1: replaced "a realistic target number" with what stays unknown until the provider or insurer responds (no target number or range) | The template contradicted the corrected worked example and the "do not promise outcomes" anti-pattern | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
