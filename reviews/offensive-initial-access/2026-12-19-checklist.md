# Review checklist: `offensive-initial-access`

- **Skill:** Offensive Initial Access (`offensive-initial-access`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/snailsploit/claude-red @ `6196ba7464662de34e8744d359f175d1a7bca530` (path `Skills/infrastructure/offensive-initial-access`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2024-2025 SnailSploit / Kai Aizen
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1085 B); SKILL.md (65896 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/offensive-initial-access/2026-12-19-scan.json` - 0 hard failures; findings disposition: 6 findings, all non-hard: package-install/registry lines inside technique examples; nothing is executed by the skill. Not a rejection.
- **Category (final):** primary `engineering/security`, also `['engineering/devops']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Added an `## Authorized use only` section (written scope and permission; confirm target and authorization with the user first; never test systems without permission or phish real people outside an approved engagement). Changed files: `SKILL.md`; recorded in `CHANGES.md`, notice at the top of each changed file.
- **Safety notes:** Authorized-engagement red-team knowledge checklist; no code is bundled and nothing in it is executed by the skill. It is offensive material, so an authorization guard was added. Domains in the text are examples/documentation references. No credentials or persistence.
- **Human sign-off:** pending (named maintainer required).
