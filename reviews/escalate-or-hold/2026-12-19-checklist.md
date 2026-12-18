# Review checklist: `escalate-or-hold`

- **Skill:** Escalate or Hold (`escalate-or-hold`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/escalate-or-hold`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE (1071 B), SKILL.md (4838 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `engineering/devops`, also `["sales/support"]`. Target was `engineering/architecture`; an on-call/support escalation decision, so devops (with support) fits.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Replaced two dangling sibling-skill links with plain text (R9) in `SKILL.md` - `modified: true`, see `CHANGES.md`.
- **Safety notes:** The optional `node integrations/jev/decide.mjs` adapter is not shipped in this skill folder (it lives in the upstream repo); the skill explicitly says the assistant estimates and labels the estimate without it, so no code is required or executed. Two dangling sibling-skill links were replaced with plain text (R9).
- **Human sign-off:** pending (named maintainer required).
