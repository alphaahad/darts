# Review checklist: `openclaw-session-cleaner`

- **Skill:** OpenClaw Session Cleaner (`openclaw-session-cleaner`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/chujianyun/skills @ `f4bebed29908693badfd6a5cd95e223eb06bfb90` (path `skills/openclaw-session-cleaner`, retrieved 2026-12-19)
- **Licence:** CC-BY-NC-SA-4.0 - no licence inside the skill folder; the repository root holds `LICENSE-CC-BY-NC-SA` at the pinned commit, fetched and copied verbatim (`license_file`: `LICENSE-CC-BY-NC-SA`). No author copyright line in the licence text.
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE-CC-BY-NC-SA (21295 B), SKILL.md (1295 B original; 1805 B after the fix) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/openclaw-session-cleaner/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); no domains. (Scan hash is of the original intake; the fix and licence file were added afterwards.)
- **Category (final):** primary `engineering/devops`, also: none.
- **Labels:** non-commercial, copyleft (CC-BY-NC-SA-4.0).
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": ["~/.openclaw/agents/main/sessions"], "write": ["~/.openclaw/agents/main/sessions"]}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["delete old cron session .jsonl files (only after explicit user confirmation)", "rebuild sessions.json (only after explicit user confirmation)"]}
- **Modifications:** `SKILL.md` - added an explicit-confirmation and backup step before deletion (SAFETY.md R16). Recorded in `CHANGES.md`; notice at the top of the changed file.
- **Safety notes:** The original deleted old cron session files and rebuilt `sessions.json` without requiring explicit user confirmation. The fix requires the agent to list the files and total size, back up `sessions.json`, and get explicit confirmation first; the main session is kept. Operates on the OpenClaw agent's own session data at the user's request. Non-commercial licence: users may not use it commercially; share-alike applies to changes.
- **Human sign-off:** pending (named maintainer required).
