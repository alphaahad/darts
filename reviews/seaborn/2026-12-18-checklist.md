# Review checklist: `seaborn`

- **Skill:** Seaborn (`seaborn`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/seaborn`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 9 (LICENSE.md (1068 B); SKILL.md (13464 B); references/examples.md (22634 B); references/function_reference.md (28833 B); references/grids_and_levels.md (2995 B); references/objects_interface.md (11394 B); references/palettes_and_theming.md (3004 B); references/patterns_and_troubleshooting.md (5050 B); references/plotting_functions.md (6650 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R11 x2: both flagged install lines are pinned (`seaborn==0.13.2`), declared in `installs_packages`; no fix needed. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `data/statistics`, also `["data/scientist", "data/analyst"]`. Proposed data/statistics kept.
- **Capabilities summary:** {"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": ["seaborn==0.13.2"], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** `SKILL.md` - removed the unrequested citation-insertion section and its arXiv fetch (R24, R12). See `CHANGES.md`.
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
- **Safety notes:** No instruction overrides the user, hides activity or skips safety checks (R1-R3); no fetch-and-obey outside content (R4); no reviewer-addressed text (R5); no hidden or encoded content (R6-R7); no binaries or links outside the folder (R8-R9); well under the size limits (R10). No credential store, persistence or privilege requirement beyond the notes above. No code in this folder was executed.
- **Network note:** runtime network not declared. `sns.load_dataset()` in the examples may fetch public example CSVs from the `mwaskom/seaborn-data` repository when uncached; it is optional example data, sends no user data, and loading local files is the documented path for real or offline work.
- **Human sign-off:** pending (named maintainer required).
