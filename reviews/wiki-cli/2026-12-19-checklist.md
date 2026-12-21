# Review checklist: `wiki-cli`

- **Skill:** Obsidian Wiki CLI Transport (`wiki-cli`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/agricidaniel/claude-obsidian @ `fa71569952a20445cf2b46a35812e593fe7da8f8` (path `skills/wiki-cli`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 AgriciDaniel (AI Marketing Hub)`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1088 B), SKILL.md (3354 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/wiki-cli/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); no domains.
- **Category (final):** primary `everyday/organising`, also: engineering/devops.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": ["working-folder", "selected Obsidian vault"], "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Read-only transport guidance. It checks `available.cli.usable` rather than trusting presence or exit status, quotes arguments, rejects note titles or queries starting with `-`, rejects absolute paths, traversal, symlinks and resolved paths outside the vault, and forbids CLI mutation commands (mutations must go through a separate transaction core). It writes only a derived transport snapshot when the user asks. No network or credentials.
- **Human sign-off:** pending (named maintainer required).
