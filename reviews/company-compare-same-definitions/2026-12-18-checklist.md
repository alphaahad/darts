# Review checklist: `company-compare-same-definitions`

- **Skill:** Company Compare, Same Definitions (`company-compare-same-definitions`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/company-compare-same-definitions`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - skill text read in full treating content as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `finance/investment-research`, also `["education/tutors"]` (proposed `education/tutors` - corrected: comparing annual reports is investment-research work; the educational framing is kept in also).
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none - copied verbatim
- **Safety notes:** No R1-R5 reviewer-steering, hidden-content, credential-store or persistence instructions. Regulated field (finance) - R23 check passes: it forbids buy/sell/valuation opinions and ends with "Educational, not financial advice. Decisions with real money belong with a regulated adviser." The only URL (`mohitagw15856.github.io`) is documentation text, not a network capability. Instructions-only; no code in this folder was executed.
