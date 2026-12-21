# Review checklist: `office-to-md`

- **Skill:** Office to Markdown (`office-to-md`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/claude-office-skills/skills @ `9c4c7d5cd2813a8936bf2c9fdb174ea883b85a11` (path `office-to-md`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Claude Office Skills Contributors
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1090 B); SKILL.md (12841 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/office-to-md/2026-12-19-scan.json` - 0 hard failures; findings disposition: 5 findings, all non-hard: `pip install markitdown` variants in the Installation section are human setup documentation, not agent instructions; the agent must ask before installing. Not a rejection.
- **Category (final):** primary `everyday/paperwork`, also `['business/admin', 'data/spreadsheets']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Replaced the placeholder frontmatter `description` (`">"`) with a real one-line description. Changed files: `SKILL.md`; recorded in `CHANGES.md`, notice at the top of each changed file.
- **Safety notes:** Local markitdown conversion; writes only in the working folder. The optional vision-model example would use the user's own Anthropic client if run; it is not required. No credentials or persistence declared.
- **Human sign-off:** pending (named maintainer required).
