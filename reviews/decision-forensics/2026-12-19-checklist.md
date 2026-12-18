# Review checklist: `decision-forensics`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/decision-forensics`)
- **Content SHA-256:** `171fb53a60ae2315710f27bce1a5685db21ab07923429cfdf09f69ec8366bbfb`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `business/project-management` (also: `product/pm`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 3 of 3 in full

## Scan findings
- Hard failures: 0; findings: none.
- URL domains: mohitagw15856.github.io (attribution link at the end of SKILL.md only; not contacted at runtime).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content; no commands to run. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No runtime network use; the only domain is a text link. |
| F. Credentials and personal data | Pass | No credential access; the worked example uses first names only in a fictional Slack thread. |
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
Instruction-only skill for reconstructing decisions from threads. It explicitly refuses to adjudicate or attribute beyond the text - good practice, no safety concern.

## Decision
**Prepared** - awaiting named human sign-off.
