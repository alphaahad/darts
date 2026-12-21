# Review checklist: `ablation-planner`

- **Skill:** Ablation Planner (`ablation-planner`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/ablation-planner`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 wanshuiyin
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1067 B), SKILL.md (5137 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/ablation-planner/2026-12-19-scan.json` - 0 hard failures. 2 R14 hits (lines 25, 28): reads of project CLAUDE.md / research_contract.md for compute context, not changes to the agent's configuration. No other hits. Domains in text: none.
- **Category (final):** primary `data/scientist`, also `engineering/ml-ai`, `education/researchers`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Plans ML ablation studies: reads project files, asks the Codex MCP tool to design ablations, then writes configs and logs in the working folder. The `Bash(*)` tool grant is broad but the instructions only run training/inspection commands in the user's project.
- **Network and URLs:** none in the text.
- **Human sign-off:** pending (named maintainer required).
