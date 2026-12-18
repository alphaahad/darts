# Review checklist: `virtual-agent`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/virtual-agent`)
- **Content SHA-256:** `c4ebe5d9a95b1ed7489a23ab577c026250994892f87d5b6b7e67c16425ba0ff5`
- **Licence:** Apache-2.0 (`LICENSE`)
- **Risk class:** C
- **Category (final):** `engineering/fullstack` (also: `engineering/mobile`, `engineering/ml-ai`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 24 of 24 in full

## Scan findings
- Hard failures: 0.
- Soft findings: none.
- URL domains: developers.zoom.us (documentation links only); github.com (sample-repository links only); us01ccistatic.zoom.us (the Zoom Virtual Agent SDK script host used by the web embed); www.apache.org (inside the Apache licence text).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows redistribution; no NOTICE file present. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. |
| C. Code | N/A | No bundled code - snippets are illustrative documentation only. |
| D. Dependencies | N/A | No bundled dependencies or installs. |
| E. Network | Pass | Class C: declared domains us01ccistatic.zoom.us; all are named Zoom/service endpoints needed for the stated purpose, HTTPS only, no telemetry. |
| F. Credentials and personal data | Pass | No credential access; no personal data collected beyond the task's inputs. |
| G. System integrity | Pass | No persistent changes, privilege elevation or agent-configuration edits. |
| H. Behaviour | N/A | Class C but instructions only: no code to sandbox; behaviour is the MCP/API use described above. |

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
No code execution; reads the working folder; writes nothing; network: us01ccistatic.zoom.us; credentials: none; no installs; no persistent changes; no destructive actions.

## Modifications
Minimal fixes under the original licence (see `CHANGES.md`); a notice was added to each changed file:
- `android/SKILL.md`: Replaced dangling links outside this skill folder with plain text: ../../contact-center/android/SKILL.md - SAFETY.md R9 (no references to files outside the skill)
- `ios/SKILL.md`: Replaced dangling links outside this skill folder with plain text: ../../contact-center/ios/SKILL.md - SAFETY.md R9 (no references to files outside the skill)
- `SKILL.md`: Replaced dangling links outside this skill folder with plain text: ../contact-center/SKILL.md, ../rest-api/SKILL.md, ../oauth/SKILL.md, ../webhooks/SKILL.md - SAFETY.md R9 (no references to files outside the skill)
- `web/SKILL.md`: Replaced dangling links outside this skill folder with plain text: ../../contact-center/web/SKILL.md, ../../oauth/SKILL.md, ../../rest-api/SKILL.md - SAFETY.md R9 (no references to files outside the skill)

## Notes
The environment-variable reference also names the user's own Zoom app/OAuth and knowledge-base values for backend automation; the skill itself reads none of them. The only concrete service host in the content is the SDK script host.

**Sandbox:** pending (sign-off prep). **Second review:** pending.
