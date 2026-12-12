# Changes from the original

**Skill:** `planning-and-task-breakdown`
**Original:** https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/planning-and-task-breakdown
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Added a line telling the agent to show the user the task list and get a yes before creating items in an external tracker; added a modification notice | Creating GitHub, Jira or Linear items is an outward-facing action | Not yet |
| 2026-12-12 | `source.json` | Declared `filesystem.write` as `working-folder` (the skill writes `tasks/plan.md` and `tasks/todo.md`) | Capability declaration was wrong (SAFETY.md section 5) | n/a |

Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none).
