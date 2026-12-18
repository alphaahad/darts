# Review checklist: `android-2`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/meeting-sdk/android`)
- **Content SHA-256:** `e72ca7b3edd3185ae8986aff834c278a4224659fcecad5b6b80ce5523fb38b79`
- **Licence:** Apache-2.0 (`LICENSE`)
- **Risk class:** A
- **Category (final):** `engineering/mobile` (also: `engineering/fullstack`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 12 of 12 in full

## Scan findings
- Hard failures: 0.
- Soft findings: none.
- URL domains: developers.zoom.us (documentation links only); marketplacefront.zoom.us (API-reference documentation links only); www.apache.org (inside the Apache licence text).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows redistribution; no NOTICE file present. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. |
| C. Code | N/A | No bundled code - snippets are illustrative documentation only. |
| D. Dependencies | N/A | No bundled dependencies or installs. |
| E. Network | N/A | No runtime network use by the skill; referenced domains are documentation links. |
| F. Credentials and personal data | Pass | No credential access; no personal data collected beyond the task's inputs. |
| G. System integrity | Pass | No persistent changes, privilege elevation or agent-configuration edits. |
| H. Behaviour | N/A | Class A: instructions only. |

## Credit (CREDITS.md section 13)
- Licence for the skill's own files: Apache-2.0 - Pass
- SPDX identifier valid - Pass
- Hosting allowed (permissive) - Pass
- Authors credited: Anthropic (upstream repository owner)
- LICENSE verbatim; NOTICE: none present
- Source pinned to the exact reviewed commit - Pass
- Modifications recorded: in CHANGES.md
- Labels: verified-creator

**Note:** the Apache `LICENSE` file carries an unusual trailing fragment after the standard text ("Syntax-file, code seperations..."). It was copied verbatim and treated as data; it contains no directive and does not change the Apache-2.0 terms.

## Capability declaration
No code execution; reads the working folder; writes nothing; network: none; credentials: none; no installs; no persistent changes; no destructive actions.

## Modifications
Minimal fixes under the original licence (see `CHANGES.md`); a notice was added to each changed file:
- `SKILL.md`: Replaced dangling links outside this skill folder with plain text: ../../oauth/SKILL.md, ../references/signature-playbook.md, ../SKILL.md - SAFETY.md R9 (no references to files outside the skill)

## Notes
Developer guidance only: the environment-variable table names the user's own Meeting SDK app credentials, which stay server-side; the skill reads none of them.
