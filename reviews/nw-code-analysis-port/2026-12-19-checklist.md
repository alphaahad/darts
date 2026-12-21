# Review checklist: `nw-code-analysis-port`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nwave-ai/nwave @ `1b94bacdc998051679bfb1b26d44f5298be0b7cf` (path `nWave/skills/nw-code-analysis-port`)
- **Content SHA-256:** `a1693c9bf53d030a2f3b25b99d8307707de4cc08cc66d15fffd5810c21b9fb24` (from the automated scan)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 94 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: none.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "none" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`engineering/code-review` (also: `engineering/architecture`)

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

A reference for using the local `code-fact` CLI honestly: query first, grep last, always report which provider answered and at what confidence, and never present a noisy fallback as fact. The CLI is a local tool; no bundled code.
