# Review checklist: `clip-factory`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/clip-factory`)
- **Content SHA-256:** `ed7e61ed5c64538cdb7d31357a6d1f39e2b16026f63e00dc5aef426711e6fd14`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `media/creators` (also: `design/photo-video`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 2 of 2 in full

## Scan findings
- Hard failures: 0.
- Soft finding (R11, shell-pattern, SKILL.md:112): `npx pm-claude-skills add --skills clip-factory`. This is the upstream package's own install line for the skill, not a step the skill executes; it appears next to the browser-playground link. Disposition: informational only, no package is installed by the skill. No fix.
- URL domains: mohitagw15856.github.io (attribution/run link only; not contacted at runtime).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. The npx line is an optional install note. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No runtime network use. |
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
Instruction-only clip-selection skill. It includes an honesty gate against out-of-context clips and a rights reminder, both good practice.

## Decision
**Prepared** - awaiting named human sign-off.
