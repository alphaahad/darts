# Review checklist: `skill-forge-review`

- **Skill:** Skill Forge Review (`skill-forge-review`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/agricidaniel/skill-forge @ `2872ee9e1be8b81d48d8e6f2fe6c96225885e87b` (path `skills/skill-forge-review`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 Daniel Agrici`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1070 B) SKILL.md (5257 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/skill-forge-review/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: none.
- **Category (final):** primary `engineering/code-review`, also: none.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": ["working-folder", "~/.claude/skills"], "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Reads the skill under review - possibly from ~/.claude/skills, which is declared - and writes an eval set in the working folder. The helper scripts it cites (validate_skill.py, generate_eval_set.py, optimize_description.py) are not bundled.
- **Human sign-off:** pending (named maintainer required).
