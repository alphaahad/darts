# Review checklist: `database-migration-plan`

- **Skill:** Database Migration Plan (`database-migration-plan`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills (path `skills/database-migration-plan`, commit `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A (instructions only; no bundled code)
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings: none. URLs: one footer link to the author's site (mohitagw15856.github.io) - a link, not a request. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `engineering/backend`, also ["engineering/devops", "engineering/data-eng"]. Target was legal/compliance; corrected to engineering/backend (schema migration planning), with engineering/devops as also.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Instruction-only migration planner that emits SQL for a human or DBA to run; the skill executes nothing. It requires testing on a production-sized clone, an independent rollback per phase and explicit gating before destructive contract steps. No network or credentials.
- **Human sign-off:** pending (named maintainer required).
