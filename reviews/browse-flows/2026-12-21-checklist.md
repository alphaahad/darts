# Review checklist: `browse-flows`

- **Skill:** Browse Power Automate Flows (`browse-flows`)
- **Reviewer:** AI first pass (Batch 012 prep, cluster 21); reviewer independence: no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093` (path `plugins/power-automate/skills/browse-flows`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) Microsoft Corporation.
- **Risk class:** C (reclassified 2026-12-21 in the batch fix pass: the skill drives the user's Power Automate account through the FlowAgent MCP server, so network `make.powerautomate.com` and the user's Microsoft sign-in `POWER_AUTOMATE_MICROSOFT_SIGNIN` are declared as used)
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1141 B), SKILL.md (2787 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/browse-flows/2026-12-21-scan.json` (run on the prepared folder) - 0 hard failures. Findings: no findings. Domains in text: none. Suggested minimum class: A.
- **Findings disposition:** No scanner findings. No prompt injection, reviewer steering (R5), hidden content, exfiltration or credential access found on manual read.
- **Category (final):** primary `business/operations`, also `engineering/devops`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Read-only browsing. All Power Automate access goes through the user's own FlowAgent MCP server (Microsoft's plugin), not through anything in this skill; no bundled code and no direct network use, matching the approved `create-flow` precedent from the same repo. The skill's `allowed-tools` list only names read-type tools. Mentions of a `setup` skill and `/debug-flow` / `/create-flow` are names of sibling skills, not links to files.
- **Sandbox:** pending. **Second review:** pending.
- **Human sign-off:** pending (named maintainer required).
