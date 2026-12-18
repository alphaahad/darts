# Review checklist: `job-story-mapper`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/job-story-mapper`)
- **Content SHA-256:** `ec3df9ac1f4c2c6f50ae5134f99fb3d5fc6b90c5c5ba89966cff26b3eccc907c`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `product/pm` (also: `product/research`)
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
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content; no commands to run. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No runtime network use; the only domain is a text link. |
| F. Credentials and personal data | Pass | No credential access; the worked example uses a fictional company. |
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
Instruction-only JTBD mapping framework with template and worked example. It includes an opportunity-scoring formula and warns against conflating score with priority.

## Decision
**Prepared** - awaiting named human sign-off.
