# Review checklist: `zoom-mcp`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/zoom-mcp`)
- **Content SHA-256:** `9b2355de0fa2dbd03a7ff1e10e44b113c738cbf9358034125acd32f31cd89ca5`
- **Licence:** Apache-2.0 (`LICENSE`)
- **Risk class:** C
- **Category (final):** `engineering/ml-ai` (also: `engineering/architecture`, `engineering/backend`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 15 of 15 in full

## Scan findings
- Hard failures: 0.
- Soft finding: R14 (shell-pattern) at concepts/oauth-setup.md:7 - agent configuration: the bundled connector in [`.mcp.json`](../../../.mcp.json).
- URL domains: devforum.zoom.us (documentation/support link only); marketplace.zoom.us (app setup done by the user in a browser); mcp-us.zoom.us (Zoom MCP/Whiteboard endpoint the skill uses); mcp.zoom.us (Zoom Docs MCP endpoint the skill uses); modelcontextprotocol.io (documentation link only); support.zoom.com (documentation/support link only); us05whiteboard.zoom.us (an example Whiteboard URL in the ID-mapping explanation); webhook.site (optional OAuth callback capture aid, described for short-lived development testing only); www.apache.org (inside the Apache licence text); your-subdomain.ngrok.app (placeholder for an optional local OAuth callback tunnel); zoom.us (Zoom OAuth token endpoint used in the setup commands).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows redistribution; no NOTICE file present. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. |
| C. Code | N/A | No bundled code - snippets are illustrative documentation only. |
| D. Dependencies | N/A | No bundled dependencies or installs. |
| E. Network | Pass | Class C: declared domains mcp-us.zoom.us, mcp.zoom.us, zoom.us; all are named Zoom/service endpoints needed for the stated purpose, HTTPS only, no telemetry. |
| F. Credentials and personal data | Pass | User-supplied credentials only, from named environment variables (ZOOM_MCP_ACCESS_TOKEN, ZOOM_DOCS_MCP_ACCESS_TOKEN, ZOOM_CLIENT_ID, ZOOM_CLIENT_SECRET, ZOOM_REFRESH_TOKEN); the skill never writes them to disk. |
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
No code execution; reads the working folder; writes nothing; network: mcp-us.zoom.us, mcp.zoom.us, zoom.us; credentials: ZOOM_MCP_ACCESS_TOKEN, ZOOM_DOCS_MCP_ACCESS_TOKEN, ZOOM_CLIENT_ID, ZOOM_CLIENT_SECRET, ZOOM_REFRESH_TOKEN; no installs; no persistent changes; no destructive actions.

## Modifications
Minimal fixes under the original licence (see `CHANGES.md`); a notice was added to each changed file:
- `concepts/oauth-setup.md`: Replaced dangling links outside this skill folder with plain text: ../../../.mcp.json, ../../oauth/SKILL.md - SAFETY.md R9 (no references to files outside the skill)
- `examples/meeting-lifecycle.md`: Replaced dangling links outside this skill folder with plain text: ../../rest-api/SKILL.md - SAFETY.md R9 (no references to files outside the skill)
- `examples/search-and-act.md`: Replaced dangling links outside this skill folder with plain text: ../../rest-api/SKILL.md - SAFETY.md R9 (no references to files outside the skill)
- `SKILL.md`: Replaced dangling links outside this skill folder with plain text: ../setup-zoom-mcp/SKILL.md, ../rest-api/SKILL.md, ../oauth/SKILL.md, ../webhooks/SKILL.md, ../rtms/SKILL.md - SAFETY.md R9 (no references to files outside the skill)
- `whiteboard/SKILL.md`: Replaced dangling links outside this skill folder with plain text: ../../general/SKILL.md - SAFETY.md R9 (no references to files outside the skill)

## Notes
Uses the user's own Zoom OAuth tokens supplied through environment variables. The OAuth setup page offers `webhook.site`/`ngrok` callback capture as development-only options and warns that the authorization code is sensitive. No telemetry. The scan's one soft R14 hit is a documentation reference to the plugin's own `.mcp.json`; the skill does not change agent settings - no fix.

**Sandbox:** pending (sign-off prep). **Second review:** pending.
