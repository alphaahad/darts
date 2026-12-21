# Review checklist: `offensive-dependency-confusion`

- **Skill:** Offensive Dependency Confusion (`offensive-dependency-confusion`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/snailsploit/claude-red @ `6196ba7464662de34e8744d359f175d1a7bca530` (path `Skills/supply-chain/offensive-dependency-confusion`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2024-2025 SnailSploit / Kai Aizen
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1085 B); SKILL.md (23800 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/offensive-dependency-confusion/2026-12-19-scan.json` - 0 hard failures; findings disposition: 6 findings, all non-hard: pip/npm install lines appear inside methodology examples (registry configuration demos, detection commands) for authorized engagements; nothing is executed by the skill. Not a rejection.
- **Category (final):** primary `engineering/security`, also `['engineering/devops']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Authorized-engagement red-team methodology: safe callbacks only, no destructive payloads, explicit cleanup and scope confirmation. Domains in the text are placeholders/examples (target.example.com, canary.researcher.example) or documentation references. No code bundled, no credentials, no persistence.
- **Human sign-off:** pending (named maintainer required).
