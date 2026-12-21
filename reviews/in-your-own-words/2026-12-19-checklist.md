# Review checklist: `in-your-own-words`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/michael-denyer/pstack-claude @ `e7a33843782be4657b28b1207c24a51cb722d96e` (path `plugins/pstack/skills/in-your-own-words`)
- **Content SHA-256:** `d29bcbfda4128bcc6c714932fb013467f699cf7d6bd319d35a04187ba77bc318`
- **Licence:** MIT (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1101 | yes |
| `SKILL.md` | 284 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: none.
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `none`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`everyday/organising` (also: `product/pm`)

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

One-instruction alignment skill: restate the user's goals and problem before starting work.
