# Review checklist: `fr-bulletin-de-paie-decoder`

- **Skill:** French Payslip (Bulletin de Paie) Decoder (`fr-bulletin-de-paie-decoder`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills (path `skills/fr-bulletin-de-paie-decoder`, commit `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A (instructions only; no bundled code)
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings: none. No URLs or domains in the content. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `finance/tax`, also ["everyday/money", "everyday/paperwork"]. Target was legal/compliance; corrected to finance/tax (payslip decoding), matching the existing payslip-decoder records, with everyday/money as also.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** see `CHANGES.md` (`modified: true`): added wording on when to consult a qualified professional
- **Safety notes:** Payslip-reading aid with an explicit not-advice line and official sources to confirm with. Added: wording on consulting an accountant or labour lawyer for a dispute or a large sum (R23). No commands, network or credentials.
- **Human sign-off:** pending (named maintainer required).
