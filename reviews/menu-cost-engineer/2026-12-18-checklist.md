# Review checklist: `menu-cost-engineer`

- **Skill:** Menu Cost Engineer (`menu-cost-engineer`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/menu-cost-engineer`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: 1 soft finding - R2 "injection-phrase" at `SKILL.md:8`, matched by the prose "can quietly run a 45% food cost". That sentence describes cost, not silent execution; false positive, no action. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `services/food-service`, also `["business/small-business"]` (proposed `services/food-service` - kept: menu costing for restaurants).
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none - copied verbatim.
- **Safety notes:** No R1-R5, hidden content, credentials or persistence. Only URL is the author's documentation line. No code executed.
