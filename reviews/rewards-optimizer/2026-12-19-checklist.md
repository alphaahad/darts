# Review checklist: `rewards-optimizer`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/rewards-optimizer`)
- **Content SHA-256:** `4456a60295a3c381a5c736b0bab1bf26dbb5b099d2bed989e378ff9135f7c184` (final prepared folder, from the re-scan; the original batch scan of the unmodified download is `1f5d290747e6e97c5080a40fb8d98a8f582751fb769f4d33111381533d6a7058`)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4458 bytes | yes |
| `CHANGES.md` | 662 bytes | yes (written by us) |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none
- Domains found: mohitagw15856.github.io (SKILL.md:75)
- Final re-scan of the prepared folder: 0 hard failure(s), 0 finding(s).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; `LICENSE` copied verbatim; no NOTICE file upstream. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use; the only URLs are text links, not calls. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`everyday/money` (also: `everyday/shopping`)

## Findings disposition and modifications

Modified - see `skills/rewards-optimizer/CHANGES.md`: Added a short professional-advice boundary: general information, not financial advice; debt, tax or large commitments go to a qualified financial adviser. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Credit-card rewards optimiser. Finance-adjacent, so a professional-advice boundary was added (see CHANGES.md); it already led with pay-in-full guardrails and never encourages overspending. Instruction-only.
