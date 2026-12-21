# Review checklist: `job-profitability-analyzer`

- **Skill:** Job Profitability Analyzer (`job-profitability-analyzer`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `job-profitability-analyzer`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 OneWave AI
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1067 B); SKILL.md (2944 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/job-profitability-analyzer/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings)
- **Category (final):** primary `finance/accounting`, also `['business/small-business', 'business/operations']`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Added a `## Professional boundary` section (not financial, tax or accounting advice; tell the user to consult a qualified accountant or financial adviser). Changed files: `SKILL.md`; recorded in `CHANGES.md`, notice at the top of each changed file.
- **Safety notes:** Reads business spreadsheets and writes one report in the working folder; no network, credentials or persistence. Finance is a regulated market, so the R23 boundary was added.
- **Human sign-off:** pending (named maintainer required).
