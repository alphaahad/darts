# Review checklist: `md-to-office`

- **Skill:** Markdown to Office (`md-to-office`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/claude-office-skills/skills @ `9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11` (path `md-to-office`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Claude Office Skills Contributors
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1090 B); SKILL.md (11239 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/md-to-office/2026-12-19-scan.json` - 0 hard failures; findings disposition: 2 findings, all non-hard: `sudo apt-get install pandoc` (R15) and `pip install pypandoc` (R11) in the Installation section are human setup documentation, not agent instructions; if the tools are missing the agent must ask before installing. Not a rejection.
- **Category (final):** primary `everyday/paperwork`, also `['business/admin', 'engineering/fullstack']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Replaced the placeholder frontmatter `description` (`">"`) with a real one-line description. Changed files: `SKILL.md`; recorded in `CHANGES.md`, notice at the top of each changed file.
- **Safety notes:** Local Pandoc conversion; writes only in the working folder. No network, credentials or persistence from the skill itself.
- **Human sign-off:** pending (named maintainer required).

## Re-grade, 2026-12-21

Re-graded under the 2026-12-21 rule (network through the agent's own tools): kept **Class A**. The matches are documentation or code examples for the user's own application, or local commands; the agent does not change remote state or use user credentials as part of the skill.
