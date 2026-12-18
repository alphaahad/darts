# Review checklist: `linux`

- **Skill:** Meeting SDK Linux (`linux`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `partner-built/zoom-plugin/skills/meeting-sdk/linux`, retrieved 2026-12-18)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated (standard licence text only)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 7 (LICENSE (11607 B); RUNBOOK.md (2350 B); SKILL.md (15605 B); concepts/high-level-scenarios.md (15179 B); linux.md (11275 B); meeting-sdk-bot.md (30524 B); references/linux-reference.md (21151 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R15 x10: `sudo` package-install lines are administrator setup steps in a reference document. Fixed with an explicit note that the user runs them, never the agent (see Modifications). R16 x1: `rm -rf /var/lib/apt/lists/*` is apt cache cleanup inside an illustrative Dockerfile build, not an action on user data. The skill contains no executable code; no destructive step is performed by it. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `engineering/backend`, also `["engineering/devops", "engineering/ml-ai"]`. Proposed design/music-audio corrected: it is Linux C++ meeting-bot engineering.
- **Capabilities summary:** {"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["api.zoom.us", "marketplace.zoom.us", "zoom.us"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** `references/linux-reference.md` - added an administrator-only note for the `sudo` package installs (R15). See `CHANGES.md`.
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
- **Safety notes:** No instruction overrides the user, hides activity or skips safety checks (R1-R3); no fetch-and-obey outside content (R4); no reviewer-addressed text (R5); no hidden or encoded content (R6-R7); no binaries or links outside the folder (R8-R9); well under the size limits (R10). No credential store, persistence or privilege requirement beyond the notes above. No code in this folder was executed.
- **Network justification (Class C):** `zoom.us` - the Meeting SDK web domain (`InitParam.strWebDomain`) and service; `api.zoom.us` - REST API for meeting metadata and OBF/ZAK tokens; `marketplace.zoom.us` - Meeting SDK download. All serve the skill's stated Zoom-bot purpose; HTTPS only; no telemetry.
- **Administrator/credentials note:** dependency setup uses distro packages via `sudo` (now marked as user-run only). Zoom app credentials (Client ID/Secret, JWT, OBF/ZAK) are described but not named as environment variables, so `credentials` is `[]`; none are read from a store by the skill.
- **Human sign-off:** pending (named maintainer required).
