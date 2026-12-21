# Review checklist: `coauthor-brief`

- **Skill:** Co-Author Brief (`coauthor-brief`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/pedrohcgs/claude-code-my-workflow @ `fe7077463c06e6d1572bb6c13d1b00525a4ff28e` (path `.claude/skills/coauthor-brief`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Pedro H. C. Sant'Anna
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (`LICENSE`, `SKILL.md`) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 1 soft R11 mention (`pip install -r requirements.txt` inside an example of how to restore an environment), 0 hard failures.
- **Category (final):** primary `education/researchers`, also `business/project-management`, `data/scientist`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** None - copied verbatim (`modified: false`).

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). It explicitly says never to copy restricted data, live extract paths or credentials into the brief. |
| C. Code | N/A | No bundled code; git commands are ordinary local commands. |
| D. Dependencies | Pass with note | The `pip install -r requirements.txt` line is an illustrative restore command for the human co-author inside a reproduce section, not an instruction to the agent to install packages; nothing is installed by the skill itself. |
| E. Network | N/A | No network use; `git log`/`diff` are local. |
| F. Credentials and personal data | Pass | No credential access; it handles restricted-data *access process* only, never the data or credentials. |
| G. System integrity | Pass | Writes one brief under `quality_reports/handoffs/`; no privilege elevation; no agent-config changes. |
| H. Behaviour | N/A | Class A. |
| Credit line | Pass | Pedro H. C. Sant'Anna credited with a link to the exact reviewed commit. |

## Notes

Cross-references sibling skills and rules files from the same plugin (`checkpoint`, `commit`, `confidential-data.md`) that are not part of this download; they are navigation aids only. Useful and safe as an academic handoff skill.

**Human sign-off:** pending (named maintainer required).
