# Changes from the original

**Skill:** `documentation-and-adrs`
**Original:** https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/documentation-and-adrs
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | `git fetch --unshallow` now runs only after the user says yes; otherwise the answer is 'can't tell' | It contacts the user's git remote and downloads history, so it needs per-action confirmation | Not yet |

Each changed file also starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
