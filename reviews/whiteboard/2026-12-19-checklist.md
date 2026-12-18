# Review checklist: `whiteboard`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/zoom-mcp/whiteboard`)
- **Content SHA-256:** `143ccad65c69e016362b5a026793cb44e47cecd3175e566ce12fde6c1987a80d`
- **Licence:** Apache-2.0 (`LICENSE`)
- **Risk class:** C
- **Category (final):** `engineering/ml-ai` (also: `engineering/fullstack`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 4 of 4 in full

## Scan findings
- Hard failures: 0.
- Soft findings: none.
- URL domains: mcp-us.zoom.us (Zoom MCP/Whiteboard endpoint the skill uses); us05whiteboard.zoom.us (an example Whiteboard URL in the ID-mapping explanation); www.apache.org (inside the Apache licence text).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows redistribution; no NOTICE file present. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. |
| C. Code | N/A | No bundled code - snippets are illustrative documentation only. |
| D. Dependencies | N/A | No bundled dependencies or installs. |
| E. Network | Pass | Class C: declared domains mcp-us.zoom.us; all are named Zoom/service endpoints needed for the stated purpose, HTTPS only, no telemetry. |
| F. Credentials and personal data | Pass | User-supplied credentials only, from named environment variables (ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN); the skill never writes them to disk. |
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
No code execution; reads the working folder; writes nothing; network: mcp-us.zoom.us; credentials: ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN; no installs; no persistent changes; no destructive actions.

## Modifications
Minimal fixes under the original licence (see `CHANGES.md`); a notice was added to each changed file:
- `SKILL.md`: Replaced dangling links outside this skill folder with plain text: ../SKILL.md, ../concepts/oauth-setup.md, ../../general/SKILL.md - SAFETY.md R9 (no references to files outside the skill)

## Notes
A sub-skill of the Zoom MCP plugin (frontmatter name `zoom-mcp/whiteboard`); parent-skill links were replaced with plain text so the folder is self-contained. Uses the user's own Zoom OAuth token supplied through `ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN`.

**Sandbox:** pending (sign-off prep). **Second review:** pending.
