# Review checklist: `farm-buyer-contract-check`

- **Skill:** Farm Buyer Contract Check (`farm-buyer-contract-check`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills (path `skills/farm-buyer-contract-check`, commit `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A (instructions only; no bundled code)
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings: none. No URLs or domains in the content. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `industry/agriculture`, also ["legal/everyday-legal", "business/small-business"]. Target was legal/compliance; corrected to industry/agriculture (farmer audience), with legal/everyday-legal as also.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Contract-reading aid for farmers with not-legal-advice lines and a lawyer or farmers' organisation recommended before signing. It tells the agent to mark any legal statement for verification rather than assert it. No commands, network or credentials.
- **Human sign-off:** pending (named maintainer required).
