# Review checklist: `nw-agent-creation-workflow`

- **Skill:** Agent Creation Workflow (`nw-agent-creation-workflow`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nwave-ai/nwave @ `1b94bacdc998051679bfb1b26d44f5298be0b7cf` (path `nWave/skills/nw-agent-creation-workflow`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Alessandro Di Gioia & Michele Brissoni
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1095 B); SKILL.md (9129 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/nw-agent-creation-workflow/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings)
- **Category (final):** primary `engineering/ml-ai`, also `['product/pm']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Writes agent and skill files in the working folder; runs only local line-count and docgen commands named in the text. No network, credentials or persistence.
- **Human sign-off:** pending (named maintainer required).
