# Review checklist: `tw-income-tax-filing-prep`

- **Skill:** Income Tax Filing Prep (Taiwan) (`tw-income-tax-filing-prep`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills (path `skills/tw-income-tax-filing-prep`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: none. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `finance/tax`, also `['everyday/paperwork']`. Target was `everyday/home`; corrected to `finance/tax` (Taiwan income tax filing), with paperwork as also.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** see `CHANGES.md` (`modified: true`): added wording on when to consult a qualified professional
- **Safety notes:** Instruction-only. Computes no tax and supplies no exemption or deduction amounts; every figure and period is to confirm with the 國稅局. A line on when to consult the tax office or a qualified professional was added (R23).
- **Human sign-off:** pending (named maintainer required).
