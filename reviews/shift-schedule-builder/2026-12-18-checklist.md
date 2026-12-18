# Review checklist: `shift-schedule-builder`

- **Skill:** Shift Schedule Builder (`shift-schedule-builder`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/shift-schedule-builder`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `services/food-service`, also `["people/hr-ops"]` (proposed `services/food-service` - kept: restaurant/retail rota building; HR ops added).
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none - copied verbatim.
- **Safety notes:** No R1-R5, hidden content, credentials or persistence. It flags overtime, rest and minor-hour guardrails but makes no legal-advice claim; the reviewer notes it is not a compliance determination. Only URL is the author's documentation line. No code executed.
