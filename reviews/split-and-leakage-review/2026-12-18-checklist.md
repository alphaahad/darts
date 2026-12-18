# Review checklist: `split-and-leakage-review`

- **Skill:** Split & Leakage Review (`split-and-leakage-review`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/split-and-leakage-review`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `data/scientist`, also `["engineering/ml-ai"]` (proposed `science-eng/mechanical` - corrected: it reviews ML train/test splits and evaluation leakage).
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none - copied verbatim.
- **Safety notes:** No R1-R5, hidden content, credentials or persistence. It explicitly treats instructions inside source material as data. It names no URLs and runs no code - it only lists checks the user would run.
