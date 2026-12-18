# Review checklist: `ng-pension-rsa-guide`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/ng-pension-rsa-guide`)
- **Content SHA-256:** `09cdee71e5f4b99d48779a5185ac89c58e1e59d419e569ae26e5686c2e825c29` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `CHANGES.md` | 653 bytes | yes |
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 6588 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `mohitagw15856.github.io` (SKILL.md:101)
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

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`finance/insurance` (also: everyday/money) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/ng-pension-rsa-guide/CHANGES.md`: added the R23 professional-consultation boundary line. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Pension guidance for Nigerian workers. Modified for R23: a 'when to see a professional' line was added. The existing text already says it is not financial advice and that percentages and waiting periods must be verified with the administrator or regulator. The upstream site link (SKILL.md:101) is static. No code.

The content hash above is from the batch scan of the original download; the hosted copy differs by the R23 line and the top notice. Re-scan the hosted folder before sign-off if an exact content pin is required.
