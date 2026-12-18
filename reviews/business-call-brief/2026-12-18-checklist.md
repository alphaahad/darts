# Review checklist: `business-call-brief`

- **Skill:** Business Call Brief (`business-call-brief`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/business-call-brief`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `business/admin`, also `["everyday/paperwork"]` (proposed `services/food-service` - corrected: it is a general brief for an AI assistant making a business call, not a restaurant skill).
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none - copied verbatim.
- **Safety notes:** No R1-R5, hidden content, credentials or persistence. It requires AI self-disclosure on the call, forbids giving payment details or one-time codes by voice, and requires coming back for deposits, fees or contract terms - good confirmation discipline. It explicitly declines to state recording/automated-call law and tells the user to check locally. No URLs. No code executed.
