# Changes by Darts

Original: https://github.com/michael-denyer/pstack-claude/tree/e7a33843782be4657b28b1207c24a51cb722d96e/plugins/pstack/skills/automate-me (MIT, Copyright (c) 2026 Lauren Tan, Copyright (c) 2026 Michael Denyer). Our changes are offered under the same licence. The authors have not reviewed or endorsed them.

## 2026-12-21

File changed: `SKILL.md` (notice added at the top).

- **Unbundled script removed.** Step 1 ran `node <plugin>/skills/reflect/scripts/claude-project-dir.mjs`, a script from another skill that is not part of this one. It now confirms the session's transcript folder with the user. Why: the skill must not run code it does not ship and we did not review.
- **No writes to the agent's personal configuration.** Removed the option to write the mode skill into `${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills/`; update mode writes the revised file in the project and the user copies it. Why: SAFETY.md R14 (no changes to the agent's own instructions outside the working folder).
- **Confirmed commit and PR.** "Commit and open a PR" now needs the user's confirmation. Why: R21 (publishing on the user's behalf).

## 2026-12-27 (Darts)

- `SKILL.md`: Removed five dangling relative links to `../poteto-mode/references/*` outside this skill folder. (SAFETY.md R9). Original: https://github.com/michael-denyer/pstack-claude/tree/e7a33843782be4657b28b1207c24a51cb722d96e/plugins/pstack/skills/automate-me
