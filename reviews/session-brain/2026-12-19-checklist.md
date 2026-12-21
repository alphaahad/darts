# Review checklist: `session-brain`

- **Skill:** Session Brain (`session-brain`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ar9av/obsidian-wiki @ `9882997bc454841955b5bd7eb20153e6fd60b4cc` (path `skills/session-brain`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 Ar9av`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1062 B), SKILL.md (3977 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/session-brain/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); no domains.
- **Category (final):** primary `engineering/fullstack`, also: everyday/organising.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": ["working-folder", "~/.claude"], "write": ["~/.claude/session-brain"]}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Instruction-only workflow around the local `obsidian-wiki` CLI. It reads Claude session history under `~/.claude` and writes only the derived sidecar graph under `~/.claude/session-brain`; it explicitly never writes to the vault. No network, credentials or destructive steps; the only "open" is a local HTML file.
- **Human sign-off:** pending (named maintainer required).
