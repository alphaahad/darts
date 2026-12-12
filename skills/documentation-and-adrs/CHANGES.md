# Changes from the original

**Skill:** `documentation-and-adrs`
**Original:** https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/documentation-and-adrs
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | The agent no longer runs `git fetch --unshallow`; when the shallow boundary cuts the pair it answers "can't tell" and tells the user they can run it themselves, then re-run the check (replaces the earlier ask-then-run wording) | The agent running it is network use to an unknown remote, which Class B cannot declare | Not yet |
| 2026-12-12 | `SKILL.md` | Agent instruction files (CLAUDE.md etc.): changes are proposed to the user, not made unasked; checklist item reworded to match | Checklist G, R14 | Not yet |

Each changed file also starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
