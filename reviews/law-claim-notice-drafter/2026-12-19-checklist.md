# Review checklist: `law-claim-notice-drafter`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/law-claim-notice-drafter`)
- **Content SHA-256:** `c7bdf087a8d9cc13108cb275fa9c59fe506e2b4cc81b0c9ba79c3e4794e2bf44`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `legal/contracts` (also: `legal/litigation`)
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
- Pass. The instructions say it is "a drafting and organising aid for lawyers, not legal advice and not a source of law", require every rule/time limit/threshold to be marked for the responsible lawyer to verify, and tell the agent to check firm policy before putting confidential material into a hosted model. It does not present output as a substitute for a qualified professional.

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
Bilingual (English/Simplified Chinese) drafting aid for claims notices. Anti-patterns explicitly forbid asserting that a notice is in time or quantifying a final claim at notice stage.

## Decision
**Prepared** - awaiting named human sign-off.
