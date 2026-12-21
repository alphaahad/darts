# Review checklist: `scienceworld-device-activator`

- **Skill:** ScienceWorld Device Activator (`scienceworld-device-activator`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/zjunlp/skillnet @ `edfbda23ac2108b59579300d050218558d20f6a6` (path `experiments/src/skills/scienceworld/scienceworld-device-activator`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 ZJUNLP`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1063 B), SKILL.md (1974 B), references/device_specifications.md (1652 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/scienceworld-device-activator/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); no domains.
- **Category (final):** primary `science-eng/lab`, also: education/students.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Instruction-only protocol for the ScienceWorld simulated environment: verify contents and state, activate, monitor, deactivate. Commands act on the simulation, not real equipment; no code, network, credentials or hidden content.
- **Human sign-off:** pending (named maintainer required).
