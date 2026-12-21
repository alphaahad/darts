# Review checklist: `create-skill`

- **Skill:** Create Skill (`create-skill`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/cherryhq/cherry-studio @ `099aa6c3b0b4a16dad7f76d7f1c2c4a771ad3fb2` (path `.agents/skills/create-skill`, retrieved 2026-12-19)
- **Licence:** AGPL-3.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated in the licence file
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (34523 B), SKILL.md (3296 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/create-skill/2026-12-19-scan.json` - 0 hard failures. no findings. Domains in text: fsf.org, www.gnu.org.
- **Category (final):** primary `engineering/fullstack`, also `engineering/architecture`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Scaffolds a new skill under `.agents/skills/`, syncs symlinks for public skills and runs local `pnpm` checks. Strong-copyleft AGPL-3.0 upstream: hosted unchanged and labelled copyleft.
- **Network and URLs:** none in the text.
- **Human sign-off:** pending (named maintainer required).
