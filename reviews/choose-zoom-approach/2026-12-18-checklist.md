# Review checklist: `choose-zoom-approach`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `partner-built/zoom-plugin/skills/choose-zoom-approach`)
- **Content SHA-256:** `c873907e9ff9a5b9fc6465ebc433f6d620c116d8b89f8520e6cab3abe1607d44`
- **Licence:** Apache-2.0 (`LICENSE`)
- **Risk class:** A
- **Category (final):** `engineering/architecture` (also: `engineering/backend`, `product/pm`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 2 of 2 in full

## Scan findings
- Hard failures: 0; findings: none.
- URL domains: www.apache.org (Apache licence text links only)

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows redistribution; no NOTICE file. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content; no commands that run or destructive steps. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No runtime network use; listed domains are text links only. |
| F. Credentials and personal data | Pass | No credential access; no personal-data collection. |
| G. System integrity | Pass | No persistent changes, privilege elevation or agent-configuration edits. |
| H. Behaviour | N/A | Class A: instructions only. |

## Credit (CREDITS.md section 13)
- Licence for the skill's own files: Apache-2.0 - Pass
- SPDX identifier valid - Pass
- Hosting allowed (permissive) - Pass
- Authors credited: Anthropic
- LICENSE verbatim; NOTICE: none present
- Source pinned to the exact reviewed commit - Pass
- Modifications recorded: yes (`CHANGES.md`)
- Labels: verified-creator

**Note:** the `LICENSE` file carries an unusual trailing note after the Apache text; it was copied verbatim and treated as data, not instructions (it contains no directive).

## Capability declaration
No code, no network, no credentials, no installs; reads the working folder; writes nothing; no destructive actions.

## Modifications
Replaced dangling links outside the skill folder with plain text: ../rest-api/SKILL.md, ../webhooks/SKILL.md, ../websockets/SKILL.md, ../meeting-sdk/SKILL.md, ../video-sdk/SKILL.md, ../zoom-apps-sdk/SKILL.md, ../zoom-mcp/SKILL.md, ../rtms/SKILL.md, ../phone/SKILL.md, ../contact-center/SKILL.md, ../virtual-agent/SKILL.md (see `CHANGES.md`).

## Notes
Zoom API surface selection guidance; documentation only, no code. Sibling skill links were dangling in this copy and were replaced with plain text.

## Decision
**Prepared** - awaiting named human sign-off.
