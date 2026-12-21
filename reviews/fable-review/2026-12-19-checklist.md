# Review checklist: `fable-review`

- **Skill:** Fable Review (`fable-review`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/davidondrej/skills @ `4594166297b4042a691047b15c196759c2553f0a` (path `skills/fable-review`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 David Ondrej`
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1069 B) SKILL.md (3935 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/fable-review/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: www.cloudroom.dev.
- **Category (final):** primary `engineering/code-review`, also: none.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["www.cloudroom.dev"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: spawns Cloudroom review threads through room-cli (www.cloudroom.dev) and returns the review verbatim. It writes brief.md in the working folder and reads $ROOM_PROJECT_ID (a project id, not a secret). It tells the agent never to spawn dummy threads.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
