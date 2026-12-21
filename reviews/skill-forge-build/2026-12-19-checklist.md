# Review checklist: `skill-forge-build`

- **Skill:** Skill Forge Build (`skill-forge-build`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/agricidaniel/skill-forge @ `2872ee9e1be8b81d48d8e6f2fe6c96225885e87b` (path `skills/skill-forge-build`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 Daniel Agrici`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1070 B) SKILL.md (5373 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/skill-forge-build/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: none.
- **Category (final):** primary `engineering/ml-ai`, also: none.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Generates skill files in the working folder. Step 8 generates an install.sh that would copy into ~/.claude if the user ran it - the skill never runs it, so persistent_changes stays false; worth a sign-off comment. The helper scripts it cites (validate_skill.py, init_skill.py) are not bundled, so those steps cannot run as written.
- **Human sign-off:** pending (named maintainer required).
