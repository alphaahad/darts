# Review checklist: `cn-farm-produce-listing`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/cn-farm-produce-listing`)
- **Content SHA-256:** `e3670d14f05ab6d6efc7442598aa95c37ccc705eb3859e42a24905a689690dae`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `industry/agriculture` (also: `services/retail`)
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
| F. Credentials and personal data | Pass | No credential access; no personal-data collection. |
| G. System integrity | Pass | No persistent changes, privilege elevation or agent-configuration edits. |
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
Instruction-only listing writer in Simplified Chinese. It refuses health/medicinal claims and uncertified 有机/绿色 terms, and says no subsidy amount, eligibility rule or deadline is stated as fact - points the user to the 乡镇政府, county 农业农村局, 市场监管 office, 村委会 or 12316.

## Decision
**Prepared** - awaiting named human sign-off.
