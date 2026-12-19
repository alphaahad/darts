# Changes

- **2026-12-19** — `SKILL.md`: the upstream `.agents/skills/devils-advocate/SKILL.md` contained only a pointer to `.claude/skills/devils-advocate/SKILL.md`, a file outside the skill folder, so it was not usable as a standalone skill. The body was replaced with those instructions, fetched from the same repository at the same pinned commit; the Claude Code `allowed-tools`/`disallowed-tools` settings were dropped, and the setup step now treats the `.claude/rules/` knowledge base as optional. Why: make the hosted copy self-contained without changing what the skill does.
