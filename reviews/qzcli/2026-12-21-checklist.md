# Review Checklist - `qzcli`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Verdict:** Dropped (not copied into skills/)
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/qzcli`)
- **Licence:** MIT
- **Content SHA-256 (upstream, from scan):** `d1e48f8fc75ff02691c90ca6a544d18758c84de950b8bcdd6700bd0007755040`
- **Scan findings:** R11 shell-pattern SKILL.md:25 (non-hard); R11 shell-pattern SKILL.md:27 (non-hard); R13 credential-path SKILL.md:47 (non-hard); R13 credential-path SKILL.md:52 (non-hard); R11 shell-pattern SKILL.md:321 (non-hard). No hard failures; each hit explained in Notes.
- **Reason:** Exceeds what Class C allows: tells the agent to `pip install` unpinned packages and `pip install -e` a git clone (R11), write credentials to `~/.qzcli/.env` and keep cookies/config in `~/.qzcli/` (R13/R14), add an MCP server to Claude Code/Codex config (R14), and talk to an organisation-specific host that cannot be declared. Fixing would remove most of the skill. Not copied.
