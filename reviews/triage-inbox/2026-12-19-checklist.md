# Review checklist: `triage-inbox`

- **Skill:** Triage Inbox (`triage-inbox`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/pedrohcgs/claude-code-my-workflow @ `fe7077463c06e6d1572bb6c13d1b00525a4ff28e` (path `.claude/skills/triage-inbox`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Pedro H. C. Sant'Anna
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1078 B); SKILL.md (10853 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/triage-inbox/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings)
- **Category (final):** primary `education/higher-ed`, also `['everyday/organising', 'business/admin']`.
- **Capabilities summary:** {"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["googleapis.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: Gmail/Google Calendar only through the session's MCP; `googleapis.com` declared. Explicitly human-gated - drafts and proposals, never sends, accepts, declines or books. Email text is treated as data, not instructions. Writes only the digest and tracker in the working folder; `bash` is in its allowed tools.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
