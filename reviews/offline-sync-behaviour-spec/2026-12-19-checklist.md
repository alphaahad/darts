# Review checklist: `offline-sync-behaviour-spec`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/offline-sync-behaviour-spec`)
- **Content SHA-256:** `217e8dd377c79f49594ea450fc617de4b09715f6e2514699088d211695f37e87`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `engineering/mobile` (also: `product/pm`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 2 of 2 in full

## Scan findings
- Hard failures: 0.
- Soft finding: R2 (injection-phrase) at SKILL.md:82 - - [ ] Do not discard queued changes on sign-out without telling the user
- URL domains: none referenced.

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file present. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. |
| C. Code | N/A | No bundled code - snippets are illustrative documentation only. |
| D. Dependencies | N/A | No bundled dependencies or installs. |
| E. Network | N/A | No runtime network use and no domains referenced. |
| F. Credentials and personal data | Pass | No credential access; no personal data collected beyond the task's inputs. |
| G. System integrity | Pass | No persistent changes, privilege elevation or agent-configuration edits. |
| H. Behaviour | N/A | Class A: instructions only. |

## Credit (CREDITS.md section 13)
- Licence for the skill's own files: MIT - Pass
- SPDX identifier valid - Pass
- Hosting allowed (permissive) - Pass
- Authors credited: Mohit Aggarwal (upstream repository owner)
- LICENSE verbatim; NOTICE: none present
- Source pinned to the exact reviewed commit - Pass
- Modifications recorded: none
- Labels: none

## Capability declaration
No code execution; reads the working folder; writes nothing; network: none; credentials: none; no installs; no persistent changes; no destructive actions.

## Modifications
None - copied verbatim.

## Notes
The scan's R2 hit is a false positive: the flagged line is an anti-pattern warning telling the agent never to discard queued changes without telling the user - the opposite of hiding activity. No fix.
