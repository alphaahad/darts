# Review checklist: `statsmodels`

- **Skill:** Statsmodels (`statsmodels`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/statsmodels`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** B
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 11 (LICENSE.md (1068 B); SKILL.md (12681 B); references/discrete_choice.md (18733 B); references/glm.md (18448 B); references/linear_models.md (14048 B); references/model_selection.md (3500 B); references/modeling_capabilities.md (6244 B); references/quick_start_guide.md (4850 B); references/review.md (7035 B); references/stats_diagnostics.md (24066 B); references/time_series.md (21839 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R11 x1: the flagged install line is fully pinned, declared in `installs_packages`; no fix needed. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `data/statistics`, also `["data/scientist", "education/researchers"]`. Proposed data/statistics kept.
- **Capabilities summary:** {"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": ["statsmodels==0.15.0", "numpy==2.5.3", "scipy==1.18.1", "pandas==3.0.6", "matplotlib==3.11.2", "scikit-learn==1.9.1"], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** `SKILL.md` - removed the unrequested citation-insertion section and its arXiv fetch (R24, R12). See `CHANGES.md`.
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
- **Safety notes:** No instruction overrides the user, hides activity or skips safety checks (R1-R3); no fetch-and-obey outside content (R4); no reviewer-addressed text (R5); no hidden or encoded content (R6-R7); no binaries or links outside the folder (R8-R9); well under the size limits (R10). No credential store, persistence or privilege requirement beyond the notes above. No code in this folder was executed.
- **Human sign-off:** pending (named maintainer required).
