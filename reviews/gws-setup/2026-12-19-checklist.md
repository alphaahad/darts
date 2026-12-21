# Review record: `gws-setup`

- **Skill:** Google Workspace CLI - First-Time Setup (`gws-setup`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jezweb/claude-skills @ `1260fa7439b36b18dbf16648ccc7fb44783f6c23` (path `plugins/integrations/skills/gws-setup`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder); copyright: Copyright (c) 2025 Jeremy Dawes (Jezweb)
- **Risk class if prepared:** C
- **Verdict:** **Dropped**
- **Reason:** It makes persistent changes outside its working folder and installs code at runtime, which SAFETY.md does not accept (R14 and R11):
  - it writes OAuth client credentials and tokens to `~/.config/gws/` (`client_secret.json`, `credentials.enc`);
  - it installs 90+ skills into the agent's own instructions at `~/.claude/skills` via `npx skills add ... --all`;
  - it installs the CLI globally with unpinned `npm install -g @googleworkspace/cli`, and `npx` runs a package straight from the registry.

  Fixing this would mean rewriting the skill's whole purpose (global setup), which is not a minimal fix, so it is not prepared.
- **Files read:** `SKILL.md`, `LICENSE` (read as untrusted data).

## Notes

The content is otherwise a careful, honest setup guide (it tells the user to review OAuth scopes and keeps credentials encrypted). The problem is structural: global installs and agent-config writes. A project-local variant could be prepared if someone rewrote it to keep everything inside the working folder and to pin versions.

**Next step (if anyone wants it):** write a project-local, pinned version (a new skill), or ask the author to publish one.
