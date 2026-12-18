# Review checklist: `debug-zoom-integration`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `partner-built/zoom-plugin/skills/debug-zoom-integration`)
- **Content SHA-256:** `362d9662f4d134ce171af032c48951dd74a7beb47b9fe9f7786afb4b2b9d3239` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 11607 bytes | yes |
| `SKILL.md` | 1124 bytes | yes |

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

`engineering/backend` (also: `engineering/fde`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/debug-zoom-integration/CHANGES.md`: Replaced dangling links outside this skill folder with plain text: ../oauth/SKILL.md, ../rest-api/SKILL.md, ../webhooks/SKILL.md, ../meeting-sdk/SKILL.md, ../video-sdk/SKILL.md, ../rtms/SKILL.md, ../zoom-mcp/SKILL.md. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Pointer skill. Its seven sibling Zoom skill references (../oauth, ../rest-api, ../webhooks, ../meeting-sdk, ../video-sdk, ../rtms, ../zoom-mcp) are not part of this download and were reduced to plain text (R9). No code, no network calls.
