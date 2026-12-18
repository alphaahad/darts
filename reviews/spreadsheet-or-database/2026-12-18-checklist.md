# Review checklist: `spreadsheet-or-database`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/spreadsheet-or-database`)
- **Content SHA-256:** `f7ec63742f87f0360c65a19f0421f057c01c91d9d8a87ab44c91843582ed2434` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off


## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 5643 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `mohitagw15856.github.io` (SKILL.md:70)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`data/spreadsheets` (also: `business/operations`, `data/data-eng`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/spreadsheet-or-database/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line; Replaced a link to a file outside this skill folder with plain text: `spreadsheet-audit`; Replaced a link to a file outside this skill folder with plain text: `migration-day-runbook`.
A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Text-only decision framework. Cross-links to sibling skills were replaced with plain text because they pointed outside the skill folder (R9).
