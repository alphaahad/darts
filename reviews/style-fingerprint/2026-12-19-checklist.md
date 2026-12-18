# Review checklist: `style-fingerprint`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/style-fingerprint`)
- **Content SHA-256:** `3e59da6e68165cfe46c0557e74047d05c9bdd8d950f78591a4ed2dbee19b6677`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `everyday/writing-help` (also: `media/editing`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 2 of 2 in full

## Scan findings
- Hard failures: 0.
- Soft findings: none.
- URL domains: mohitagw15856.github.io (the author's promotional page link, removed in the hosted copy).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file present. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. |
| C. Code | N/A | No bundled code - snippets are illustrative documentation only. |
| D. Dependencies | N/A | No bundled dependencies or installs. |
| E. Network | N/A | No runtime network use by the skill; referenced domains are documentation links. |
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
- Modifications recorded: in CHANGES.md
- Labels: none

## Capability declaration
No code execution; reads the working folder; writes to the working folder; network: none; credentials: none; no installs; no persistent changes; no destructive actions.

## Modifications
Minimal fixes under the original licence (see `CHANGES.md`); a notice was added to each changed file:
- `SKILL.md`: Removed the author's "Run this skill in your browser" promotional line - Keeps the skill free of promotion unrelated to the task (SAFETY.md R24 spirit)
- `SKILL.md`: Replaced a reference to `../professional-brain/scripts/brain_write.py` with a plain instruction to write the files - Removed a reference to an unreviewed script in a sibling skill outside this folder

## Notes
The Brain save step writes only inside the working folder (`brain/knowledge/style.md`, `context.md`); its reference to a sibling skill's unreviewed `brain_write.py` script was removed.
