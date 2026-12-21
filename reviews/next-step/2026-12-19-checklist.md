# Review checklist: `next-step`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills @ `f43666fb5885981e3a6bda3f40c59d3295124cea` (path `skills/next-step`)
- **Content SHA-256:** `7bc902fca7ca13319479b978038e402e27a4e76f0457fce5f0c7df84c09ab9c2`
- **Licence:** CC0-1.0 (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 6556 | yes |
| `SKILL.md` | 6932 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `creativecommons.org`, only inside the CC0 licence text.
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; CC0-1.0 allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use by the skill; it calls the bitwize-music MCP tools provided by the host. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`design/music-audio`

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

Public-domain dedication (CC0-1.0); the author is credited as a courtesy. The skill reads album state through MCP tools and recommends the next workflow step; it does not change anything itself.
