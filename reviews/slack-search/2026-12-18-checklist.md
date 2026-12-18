# Review checklist: `slack-search`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `92decd0c4cfae68da96a7a8d3713f252750f1ee8` (path `partner-built/slack/skills/slack-search`)
- **Content SHA-256:** `32ac88787e1c1740872b960d786b62154f5707c25b77f13507492fa666941c5a` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 11607 bytes | yes |
| `SKILL.md` | 3998 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `www.apache.org` (LICENSE:4, LICENSE:196)
- Domain note: every domain above is either a static hyperlink in the instructions or text inside the licence; the skill never instructs the agent to contact it, so `network` is declared `[]`.

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; licence allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use by the skill itself. |
| F. Credentials and personal data | Pass | No credential access; only user-supplied documents/figures are handled. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `none`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`business/operations` (also: everyday/digital-help) - chosen from the skill's actual content.

## Findings disposition and modifications

None - copied verbatim. `modified: false`, no `CHANGES.md`.

## Notes

Guidance for the Slack search tools supplied by the host's MCP connector; private search is gated on user consent. Like the hosted slack-messaging skill, it is Class A: no code and no network call of its own. The Apache LICENSE is standard text followed by an odd, non-instructional trailing note (lines 205-212); it is copied verbatim and recorded here. www.apache.org appears only inside the licence text.
