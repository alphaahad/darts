# Review checklist: `tamarind`

- **Skill:** Tamarind Bio (`tamarind`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/tamarind`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 6 (LICENSE.md (1068 B), SKILL.md (13759 B), references/api_reference.md (12434 B), references/examples.md (5438 B), references/tool_catalog.md (3983 B), references/workflows.md (11662 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `health/life-sciences`, also `["science-eng/lab", "science-eng/chemical"]`. Target was `engineering/backend`; structural biology and molecular design, so health/life-sciences.
- **Capabilities summary:** {"executes_code": ["python", "bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["app.tamarind.bio", "mcp.tamarind.bio"], "credentials": ["TAMARIND_API_KEY"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Qualified the `requests` dependency (R11) and added a research-use boundary (R23) in `SKILL.md` - `modified: true`, see `CHANGES.md`.
- **Safety notes:** Class C: the recipes contact app.tamarind.bio (REST) and optionally mcp.tamarind.bio (MCP); TAMARIND_API_KEY is sent as x-api-key. docs.tamarind.bio is a documentation link, not a runtime endpoint. Two minimal fixes: the unpinned `install requests` line now says to use the environment's pinned version (R11), and a research-use boundary was added (R23, health market). No authenticated jobs were run.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
