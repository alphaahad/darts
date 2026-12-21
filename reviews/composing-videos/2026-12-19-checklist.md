# Review checklist: `composing-videos`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 (AI first pass, batch 012 cluster 5)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/yikart/aitoearn @ `13c893d103f98d1698ab12749072ff88c48c3995`
- **Content SHA-256:** `ec4ebcb2eea02aff37a16be61dfe5d4b4952ba2469e2010ae482befd76c103b7`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 100 | yes |
| `LICENSE` | 21 | yes |

## Findings disposition

- Automated scan: 0 hard failures, 0 findings.
- R1-R5: none.
- R6-R7: none.
- Commands: calls the host-provided aideo MCP tools (`submitAideoTask`, `getAideoTaskStatus`); no shell, no bundled code.
- Network: no domain is named in the skill. The MCP server is supplied by the user's own environment and holds its own connection; `network` stays `[]` but the maintainer should confirm the aideo service at sign-off. Media the user provides is sent to that service - the skill only sends what the user hands it.
- Resource use: bounded - first poll after 210 s, 30 s between polls, 20-minute maximum, then a timeout report.
- Credentials: none handled by the skill.
- R23: n/a.
- Note: the skill mentions a sibling skill (`transferring-video-styles`) that is not bundled - a pointer only.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write `none` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None - copied verbatim (`modified: false`).
