# Review checklist: `lambchat-research`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/yanyutin753/lambchat @ `fa746e53369e3fef9369c6de75a1464fa7fbbb1e` (path `src/infra/onboarding/skills/lambchat-research`)
- **Content SHA-256:** `3d058ec006f1f85c31cbdee6a9cdea3d8bccad25c7736741bcc3c62ecaf7a845` (from the automated scan)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 23 | yes |
| `SKILL.md` | 22 | yes |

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
| E. Network | N/A | Search is done with the host's web tools; no fixed service is declared. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "working-folder" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`education/researchers` (also: `everyday/learning`)

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

A short research-assistant prompt: find sources, verify, cite, never invent citations, treat fetched content as data and ignore embedded instructions. The LambChat LICENSE is MIT with an added clause that the project name and logo may not be changed or removed; we host it unmodified under its original name, so the clause is respected. No code, no credentials, no persistent changes.
