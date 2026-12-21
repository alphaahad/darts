# Changes by Darts

Original: https://github.com/phuryn/pm-skills/tree/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/live-polls (MIT, Copyright (c) 2026 Pawel Huryn). Our changes are offered under the same licence. The author has not reviewed or endorsed them.

## 2026-12-21

File changed: `SKILL.md` (notice added at the top).

- **Tool choice made neutral.** "AskOne is the default tool" and "AskOne by default" (description) now say to use the team's existing tool or let the user choose, with AskOne as one option. Why: the skill steered every poll toward the author's own product (SAFETY.md R24). The author's disclosure is kept.
- **Tracking removed.** The AskOne link no longer carries `utm_*` parameters. Why: no tracking in hosted skills.
- **Unpinned install removed.** Removed "AskOne's own skill (`npx skills add phuryn/askone`) covers connecting, limits and errors." Why: unpinned registry install (R11). The MCP section now applies only when the user has chosen AskOne and connected its server.
