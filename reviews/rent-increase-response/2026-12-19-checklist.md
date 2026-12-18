# Review checklist: `rent-increase-response`

- **Skill:** Rent Increase Response (`rent-increase-response`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/rent-increase-response`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE (1071 B); SKILL.md (6517 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `everyday/home`, also `["everyday/money"]`. A tenant's practical task, so everyday/home; the target legal/everyday-legal was corrected.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim (no CHANGES.md needed).
- **Safety notes:** No R1-R5 concerns. It treats caps and notice periods as categories with verify-locally flags rather than asserted numbers and ends with a not-legal-advice line (the R23 boundary). No code, network or credentials.
- **Human sign-off:** pending (named maintainer required).
