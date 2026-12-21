# Review checklist: `gws-events-subscribe`

- **Skill:** Google Workspace Events Subscribe (`gws-events-subscribe`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/googleworkspace/cli @ `a03c82b813732736e64d62910fd98f48b01a40c7` (path `skills/gws-events-subscribe`, retrieved 2026-12-19)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated in the licence text
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (11358 B) SKILL.md (2077 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/gws-events-subscribe/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: www.apache.org.
- **Category (final):** primary `business/admin`, also: engineering/devops.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["www.googleapis.com", "pubsub.googleapis.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: drives the user-managed gws CLI against Google Workspace (declared googleapis.com hosts; Pub/Sub is used for the subscription). The file flags the write command and says to confirm with the user first. It references ../gws-shared/SKILL.md outside the package - the same layout as the hosted gws-workflow-meeting-prep.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
