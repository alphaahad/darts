# Review checklist: `hire-or-pass`

- **Skill:** Hire or Pass (`hire-or-pass`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/hire-or-pass`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE (1071 B); SKILL.md (5684 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `people/recruiting`, also `["people/managers"]`. Debrief decision support; people/recruiting as targeted.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim (no CHANGES.md needed).
- **Safety notes:** No R1-R5 concerns. It is explicitly decision support - a person owns the hire - and forbids protected characteristics or proxies in the evidence state. The optional node decide adapter is a local sibling-skill command (not run here); executes_code stays false per the professional-brain precedent. No network.
- **Human sign-off:** pending (named maintainer required).
