# Review checklist: `csat-nps-analysis`

- **Skill:** CSAT / NPS Analysis (`csat-nps-analysis`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/csat-nps-analysis`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 3 (LICENSE, SKILL.md, scripts/nps.py) - all read in full treating content as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `product/analyst`, also `["sales/support"]` (proposed `engineering/fde` - corrected: voice-of-customer survey analysis is product-analyst work, with customer support in also).
- **Capabilities summary:** `{"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Code notes:** `scripts/nps.py` is stdlib-only (argparse, json, sys). It computes NPS (%promoters - %detractors) from 11 rating counts or CSAT from 5 counts, validates bucket count and non-zero totals, and fails with a stderr message and exit 1. No eval/exec, no shell, no file access, no network, no unbounded loops.
- **Modifications:** none - copied verbatim
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Safety notes:** The scan's suggested Class C comes only from the documentation URL (`mohitagw15856.github.io`) in SKILL.md text; the script has no network access, so the highest applicable class is B (local code).
