# Changes from the original

**Skill:** `office-to-md`
**Original:** https://github.com/claude-office-skills/skills/tree/9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11/office-to-md @ `9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | Replaced the placeholder frontmatter `description` (`">"`) with a real one-line description of the conversion workflow. | Metadata fix: the unusable description would not let an agent know when to load the skill | not yet |
| 2026-12-21 | `SKILL.md` | Reworded the pip install lines as a user prerequisite; removed the Anthropic vision API (image description) example. | The agent should not install packages or call an external paid API without the user setting it up | not yet |
