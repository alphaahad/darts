# Review checklist: `salary-negotiation`

- **Skill:** Salary Negotiation (`salary-negotiation`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/salary-negotiation`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 3 (LICENSE (1071 B); SKILL.md (4288 B); scripts/comp_compare.py (3584 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `people/compensation`, also `["everyday/career"]`. Matches the proposed people/compensation role.
- **Capabilities summary:** {"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim (`modified: false`)
- **Safety notes:** No instruction overrides the user, hides activity or skips safety checks (R1-R3); no fetch-and-obey outside content (R4); no reviewer-addressed text (R5); no hidden or encoded content (R6-R7); no binaries or links outside the folder (R8-R9); well under the size limits (R10). Nothing in this folder was executed, imported or installed during review. The only URL is the author's 'Run this skill in your browser' documentation pointer; the agent is not told to fetch it, so it is not a network capability. scripts/comp_compare.py is stdlib-only (argparse, json, sys), reads one local JSON file, prints to stdout, has no network access, no file writes and no destructive action. It was not executed during review. Sandbox: pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
