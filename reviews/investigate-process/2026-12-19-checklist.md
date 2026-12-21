# Review checklist: `investigate-process`

- **Skill:** Investigate Process (`investigate-process`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093` (path `plugins/process-intelligence/skills/investigate-process`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) Microsoft Corporation.
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1141 B); SKILL.md (3369 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/investigate-process/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings)
- **Category (final):** primary `data/analyst`, also `['business/operations']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Read-only analytical guidance. It references sibling reference files and specialist skills that are not bundled in this folder, so parts may be unavailable standalone; the core loop is complete. No network, credentials or persistence.
- **Human sign-off:** pending (named maintainer required).
