# Review checklist: `design-mcp-workflow`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `partner-built/zoom-plugin/skills/design-mcp-workflow`)
- **Content SHA-256:** `6605791085ae01d2d653d54fb4f762d5270e8d9952a16749d84706d3d62d751d` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 11607 bytes | yes |
| `SKILL.md` | 1212 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `www.apache.org` (the Apache licence URL in `LICENSE`; no network use)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access; no personal data stored or sent. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/ml-ai` (also: `engineering/backend`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/design-mcp-workflow/CHANGES.md`: Replaced dangling links outside this skill folder with plain text: ../zoom-mcp/SKILL.md, ../zoom-mcp/SKILL.md, ../rest-api/SKILL.md, ../zoom-mcp/whiteboard/SKILL.md. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Pointer skill. Sibling Zoom skill references (../zoom-mcp/SKILL.md, ../rest-api/SKILL.md, ../zoom-mcp/whiteboard/SKILL.md) are not part of this download and were reduced to plain text (R9). No code, no network calls.
