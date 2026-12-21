# Review checklist: `gws-workflow-meeting-prep`

- **Skill:** Google Workspace Meeting Prep (`gws-workflow-meeting-prep`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/googleworkspace/cli @ `a03c82b813732736e64d62910fd98f48b01a40c7` (path `skills/gws-workflow-meeting-prep`, retrieved 2026-12-19)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated in the licence text
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (11358 B); SKILL.md (1212 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/gws-workflow-meeting-prep/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domain `www.apache.org` comes from the Apache licence text.
- **Category (final):** primary `business/admin`, also `['business/project-management']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "none", "write": "none"}, "network": ["www.googleapis.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: read-only Google Calendar access through the user-managed `gws` CLI; `www.googleapis.com` declared (matching the existing google-workspace-cli record). OAuth is handled by gws; the skill reads no credential. It never modifies data.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
