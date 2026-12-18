# Review checklist: `law-overseas-bid-risk-questions`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/law-overseas-bid-risk-questions`)
- **Content SHA-256:** `c2c7bc8ba51efc42de8edc94bfb87187db71493561945804963e488ae9380256` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4177 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: none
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

`legal/contracts` (also: business/strategy, legal/compliance) - chosen from the skill's actual content.

## Findings disposition and modifications

None - copied verbatim. `modified: false`, no `CHANGES.md`.

## Notes

Law-firm drafting aid for overseas tender risk questions. R23 boundary is present: 'not legal advice and not a source of law', every rule is marked for the responsible lawyer to verify, and local-counsel instructions are part of the output. No URLs, no code.
