# Changes from the original

**Skill:** `personal-finance`
**Original:** https://github.com/genspark-ai/genoffice/tree/f444c55a2ca04a8581bf84645a9f95c64d1c65d3/skills/recommended/personal-finance
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Added user-visible 'not professional financial advice' wording and a list of situations in which to see a qualified professional (debt trouble, tax, investing, major decisions) | SAFETY.md R23 (finance is a regulated market) | Not yet |
| 2026-12-12 | `SKILL.md` | Made the tool wording host-neutral ('whatever spreadsheet tools are available') | The original assumed its own app's tools | Not yet |
| 2026-12-12 | `SKILL.md` | Replaced "Tax, social insurance and housing-fund rules follow current local regulations" with country-dependent wording that tells the user to check locally | "Housing-fund" is a China-specific scheme presented as universal | Not yet |
| 2026-12-12 | `SKILL.md` | Added a fallback: if no spreadsheet tool is available, give the same sheets as tables or CSV and say so | The skill failed silently on hosts without Excel tooling | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Added file: `LICENSE` and `NOTICE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none).
