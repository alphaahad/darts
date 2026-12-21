# Review checklist: `add-office365`

- **Skill:** Add Office 365 Outlook Connector (`add-office365`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093` (path `plugins/code-apps/skills/add-office365`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) Microsoft Corporation.`
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1141 B) SKILL.md (6113 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/add-office365/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: none.
- **Category (final):** primary `engineering/fullstack`, also: business/admin.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["api.powerplatform.com", "login.microsoftonline.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: adds an Office 365 Outlook connector and drives Power Platform through the user's `pa` CLI (declared api.powerplatform.com and login.microsoftonline.com). It says to tell the user a connection with their account may be created before running the add. It references ../../shared/*.md outside the package. No credential is read by the skill itself.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
