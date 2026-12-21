# Review checklist: `sibling-sweep`

- **Skill:** Sweeping Defect Siblings (`sibling-sweep`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/kajisho5/ffmpeg-skill @ `5d393606f424cab70e7591fac494b26305f8cd51` (path `.claude/skills/sibling-sweep`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 kajisho5
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1065 B); SKILL.md (5016 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/sibling-sweep/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings)
- **Category (final):** primary `engineering/qa`, also `['engineering/code-review']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Commands are local repository test tooling (`python3 tests/sweep.py`, `probe.py`, `check.py`); no network, credentials or persistence. Runs no candidate code.
- **Human sign-off:** pending (named maintainer required).
