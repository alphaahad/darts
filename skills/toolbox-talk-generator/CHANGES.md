# Changes from the original

**Skill:** `toolbox-talk-generator`
**Original:** https://github.com/datadrivenconstruction/DDC_Skills_for_AI_Agents_in_Construction/tree/410ed1e71e4a5c6fd231afd0c8d1e586a9f546e8/3_DDC_Insights/Safety-Quality/toolbox-talk-generator @ `410ed1e71e4a5c6fd231afd0c8d1e586a9f546e8`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed the embedded Python class and replaced it with plain instructions and topic outlines; removed the unsourced '30% fewer incidents' claim; reworded the description to what the skill produces; labelled the 6 ft and 10 ft figures as US OSHA examples and corrected the fall-protection wording; removed the broken LLM helper and the package-install line; removed the `homepage` and OpenClaw `metadata` lines (author website link, python3 requirement) from the frontmatter; made the disclaimer an instruction to tell the user, so it reaches them | Bugs in the code (undefined variable, arbitrary topic choice), unsourced statistic, features claimed but not built, thresholds stated as universal; removing code makes the skill Class A (SAFETY.md R11, R19) | Not yet |
| 2026-12-12 | `claw.json`, `instructions.md` | Deleted | OpenClaw wrapper files that pointed to the removed code and added no instructions of their own | Not yet |

Each changed file also starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
