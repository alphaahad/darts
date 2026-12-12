# Changes from the original

**Skill:** `estimator-engine`
**Original:** https://github.com/hewi333/Mom-n-Pop-Skills/tree/70a22739efb5650a27fedba4082ba48b1d53e9fd/skills/estimator-engine @ `70a22739efb5650a27fedba4082ba48b1d53e9fd`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Description narrowed to what the body does; added confirm-before-create/send rules; replaced imports of a non-existent `estimator` module with worked calculations; corrected example totals and the apartment cigarette add-on; defined confidence; author credit set to hewi333 (AI-assisted); dropped related_skills for tools not included | R19/R21: description overclaimed, actions without confirmation, phantom module, wrong arithmetic | Not yet |
| 2026-12-12 | `SKILL.md` | Removed the "Insurance claim scoping" use case | Not covered by the skill's checks (declared late) | Not yet |
| 2026-12-12 | `SKILL.md` | "Agent creates formal estimate" reworded to "drafts" | Drafts only; user confirms (R21) | Not yet |
| 2026-12-12 | `SKILL.md` | "One-Shot Recipes" section (3 code blocks) replaced by worked calculations and a batch rule | No shipped code; the agent works the numbers | Not yet |
| 2026-12-12 | `SKILL.md` | Configuration: "copy into pricing_config.json or environment variables" changed to "paste your rate card in chat or keep it in a file in your working folder" | The block is Python, and environment variables mean nothing to a no-code skill | Not yet |
| 2026-12-12 | `SKILL.md` | Estimate number checklist: ask the user for the next number, the agent keeps no counter | The agent cannot know the sequence | Not yet |
| 2026-12-12 | `SKILL.md` | Tier tables: ranges made non-overlapping (1,001-1,500; 1,501-2,500; 2,501-5,000; 5,001-10,000) to match `max_sqft` | Boundary ambiguity at 1,500, 2,500, 5,000 and 10,000 sf | Not yet |

Each changed file also starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: https://github.com/hewi333/Mom-n-Pop-Skills/tree/70a22739efb5650a27fedba4082ba48b1d53e9fd/skills/estimator-engine
```
