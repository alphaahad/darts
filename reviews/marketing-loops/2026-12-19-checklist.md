# Review checklist: `marketing-loops`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (path `skills/marketing-loops`)
- **Content SHA-256:** `9f3629d7fd3c15a1a34772eb7fc914381c0212c313787699053a10cbac872b04` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1069 bytes | yes |
| `SKILL.md` | 9589 bytes | yes |
| `evals/evals.json` | 13639 bytes | yes |
| `references/loop-catalog.md` | 71158 bytes | yes |
| `references/loop-guardrails.md` | 4998 bytes | yes |
| `references/loop-orchestration.md` | 5333 bytes | yes |
| `references/loop-state.md` | 5868 bytes | yes |
| `references/loop-template.md` | 5122 bytes | yes |
| `references/outbound-operator.md` | 5180 bytes | yes |
| `references/seo-operator.md` | 8377 bytes | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none
- Domains found: github.com (references/loop-catalog.md:61, references/seo-operator.md:88)

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use; the only URLs are text links, not calls. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`marketing/growth` (also: `marketing/seo`, `marketing/performance`, `marketing/email-crm`)

## Findings disposition and modifications

None - copied verbatim (no promotional line, no needed fix).

## Notes

Large instruction set with references and evals. Guardrails require human checkpoints, caps and a kill switch for anything that spends or publishes, and treat fetched content as untrusted. No code is bundled; domains in the text are documentation links to github.com.
