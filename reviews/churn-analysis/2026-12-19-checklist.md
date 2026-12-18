# Review checklist: `churn-analysis`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/churn-analysis`)
- **Content SHA-256:** `fe536e9564c33a982138f1f7007d564e7917ed3e64bb761b42fbb9129000d28f`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `sales/success` (also: `data/analyst`, `marketing/growth`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 5 of 5 in full

## Scan findings
- Hard failures: 0; findings: none.
- URL domains: mohitagw15856.github.io (attribution link at the end of SKILL.md only; not contacted at runtime).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. |
| C. Code | N/A | No bundled code. The optional "professional-brain" integration names sibling python scripts, but none are bundled here and no such skill exists in this collection; the skill works without it. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No runtime network use; the only domain is a text link. |
| F. Credentials and personal data | Pass | No credential access; the worked example is fictional. |
| G. System integrity | Pass | Any brain writes would be to the working folder and require a user yes; no brain is present. No privilege elevation or agent-config edits. |
| H. Behaviour | N/A | Class A: instructions only. |

## Credit (CREDITS.md section 13)
- Licence for the skill's own files: MIT - Pass
- SPDX identifier valid - Pass
- Hosting allowed (permissive) - Pass
- Authors credited: Mohit Aggarwal
- LICENSE verbatim; NOTICE: none present
- Source pinned to the exact reviewed commit - Pass
- Modifications recorded: none
- Labels: none

## Capability declaration
No code, no network, no credentials, no installs; reads the working folder; writes nothing; no destructive actions.

## Modifications
None - copied verbatim.

## Notes
Instruction-only churn-analysis framework with a report template and worked example. The conditional `professional-brain` read/write lines are inert in this collection (that skill is not present) and are not executed by this skill.

## Decision
**Prepared** - awaiting named human sign-off.
