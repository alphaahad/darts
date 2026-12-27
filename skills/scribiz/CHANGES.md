# Changes from the original

**Skill:** `scribiz`
**Original:** https://github.com/illyism/seo-skills/tree/2a9cbc690e88c286841500484602b854fc593de1/content/scribiz @ `2a9cbc690e88c286841500484602b854fc593de1`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-19 | `SKILL.md` | Added a line that MCP registration and CLI installation are user-run setup and must not be done by the agent. | Keep the skill from changing the agent's own MCP configuration or installing unpinned packages (R14/R11). | not yet |
| 2026-12-27 | `SKILL.md` | Removed `--cookies-from-browser chrome` recommendation and explicitly forbade browser-cookie flags. | Prevent reading the user's browser cookie store (`R13`, `SAFETY.md` §5). | not yet |
