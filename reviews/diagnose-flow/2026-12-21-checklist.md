# Review checklist: `diagnose-flow`

- **Skill:** Diagnose a Failed Power Automate Flow Run (`diagnose-flow`)
- **Reviewer:** AI first pass (Batch 012 prep, cluster 21); reviewer independence: no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093` (path `plugins/power-automate/skills/diagnose-flow`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) Microsoft Corporation.
- **Risk class:** C (reclassified 2026-12-21 in the batch fix pass: the skill drives the user's Power Automate account through the FlowAgent MCP server, so network `make.powerautomate.com` and the user's Microsoft sign-in `POWER_AUTOMATE_MICROSOFT_SIGNIN` are declared as used)
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1141 B), SKILL.md (6194 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/diagnose-flow/2026-12-21-scan.json` (run on the prepared folder) - 0 hard failures. Findings: no findings. Domains in text: none. Suggested minimum class: A.
- **Findings disposition:** No scanner findings. No prompt injection, reviewer steering (R5), hidden content, exfiltration or credential access found on manual read.
- **Category (final):** primary `business/operations`, also `engineering/devops`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["edit or update a flow definition, only after the user approves a previewed diff"]}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Power Automate access goes through the user's own FlowAgent MCP server, as for the approved `create-flow` precedent; no bundled code. The `allowed-tools` header lists powerful tools (delete_flow, cancel_all_runs, delete_connection, resubmit_run), but the body has an explicit 'Diagnosis and repair boundary': preview first, apply only after a later user reply approves the exact change, never bypass a denied read, omit sensitive payload values. This satisfies R16/R21; the wide tool list is noted for the human approver.
- **Sandbox:** pending. **Second review:** pending.
- **Human sign-off:** pending (named maintainer required).
