# Changes from the original

**Skill:** `skill-builder`
**Original:** https://github.com/yusufkaraaslan/skill_seekers/tree/64140df0668dc5bfe2409ae68b74701248247c99/distribution/claude-plugin/skills/skill-builder @ `64140df0668dc5bfe2409ae68b74701248247c99`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | Added a line that package installation and MCP registration are user-run setup, not agent actions. | Prevent the agent from changing its own MCP configuration or installing unpinned packages (R14/R11). | not yet |
| 2026-12-27 | `SKILL.md`, `source.json` | Required pinned versions for user-run setup and explicit confirmation for `upload_skill`/`install_skill`; updated `source.json` | SAFETY.md R11, R14, R16, R21, §5 | not yet |
