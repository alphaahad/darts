# Review checklist: `team-budget-tracker`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/team-budget-tracker`)
- **Content SHA-256:** `53ab90c4a1128f93e1eb0f9ba373ce7fc331376f6940d2f982ae877199bab613` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 6549 bytes | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none
- Domains found: mohitagw15856.github.io (SKILL.md:73)

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use; the only URLs are text links, not calls. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`finance/fpa` (also: `business/operations`)

## Findings disposition and modifications

Modified - see `skills/team-budget-tracker/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line; Added a short professional-review boundary: the tracker is an organisational tool, not financial advice; accounting, tax or investment decisions go to a qualified finance professional. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Instruction-only budget-tracking method. The only scanner-flagged phrase is "Do not let signers bypass intake", which is about people skipping the tracker, not about bypassing safety. A professional-review boundary was added because the primary role is Finance (a regulated market).
