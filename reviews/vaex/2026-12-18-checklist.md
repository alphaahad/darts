# Review checklist: `vaex`

- **Skill:** Vaex (`vaex`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/vaex`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 9 (LICENSE.md (1068 B); SKILL.md (7722 B); references/core_dataframes.md (4707 B); references/data_processing.md (7287 B); references/io_operations.md (7742 B); references/machine_learning.md (10023 B); references/performance.md (5191 B); references/review.md (4620 B); references/visualization.md (5087 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R11 x2: both flagged install lines are pinned, declared in `installs_packages`; no fix needed. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `data/scientist`, also `["data/analyst", "data/statistics"]`. Proposed data/statistics corrected: it is large-data scientific processing, primarily scientist work.
- **Capabilities summary:** {"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": ["vaex-core==4.19.0", "vaex-hdf5==0.15.0", "vaex-viz==0.6.0", "vaex-ml==0.19.0"], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** `SKILL.md` - removed the unrequested citation-insertion section and its arXiv fetch (R24, R12). See `CHANGES.md`.
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
- **Safety notes:** No instruction overrides the user, hides activity or skips safety checks (R1-R3); no fetch-and-obey outside content (R4); no reviewer-addressed text (R5); no hidden or encoded content (R6-R7); no binaries or links outside the folder (R8-R9); well under the size limits (R10). No credential store, persistence or privilege requirement beyond the notes above. No code in this folder was executed.
- **Network note:** runtime network not declared. Remote S3/GCS I/O and example-dataset downloads are documented as optional, source-verified paths that need user-configured cloud credentials; the declared workflow is local files.
- **Human sign-off:** pending (named maintainer required).
