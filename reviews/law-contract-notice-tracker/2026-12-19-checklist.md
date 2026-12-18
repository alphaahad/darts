# Review checklist: `law-contract-notice-tracker`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/law-contract-notice-tracker`)
- **Content SHA-256:** `35115051721395695c4aa7be83a3baf3fc9ed751ed5dc0183dfda795b1281e69`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `legal/contracts` (also: `legal/compliance`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 2 of 2 in full

## Scan findings
- Hard failures: 0; findings: none.
- URL domains: none.

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey - it explicitly treats instructions in source material as data; no reviewer-directed text; no hidden content; no commands to run. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network references. |
| F. Credentials and personal data | Pass | No credential access; it warns about privileged/client-confidential material and firm policy. |
| G. System integrity | Pass | No persistent changes, privilege elevation or agent-configuration edits. |
| H. Behaviour | N/A | Class A: instructions only. |

### R23 (regulated field - legal)
- Pass. It states it is "a drafting and organising aid for lawyers, not legal advice and not a source of law", marks every rule/time limit/threshold for the responsible lawyer to verify, and leaves time-bar enforceability to the lawyer.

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
Bilingual (English/Simplified Chinese) contract-notice extraction aid. It deliberately copies periods "as worded" rather than calculating dates, which avoids asserting legal conclusions.

## Decision
**Prepared** - awaiting named human sign-off.
