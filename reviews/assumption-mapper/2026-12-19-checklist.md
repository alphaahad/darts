# Review checklist: `assumption-mapper`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/assumption-mapper`)
- **Content SHA-256:** `9e00946e52c2e52ff3756e1e54d052b58cb7f1a07f097f2293cb54277083e56c` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 8420 bytes | yes |
| `references/cheap-tests.md` | 2177 bytes | yes |
| `references/worked-example.md` | 6925 bytes | yes |
| `templates/assumption-board.md` | 927 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings:
- Soft hit `R3` (injection-phrase) at `references/worked-example.md:25`: - **Rate-data coverage (Feasibility, C2/I5).** The PRD's only evidence is GridFlow's marketing claim. A vendor's "80%+ coverage" is measured against *all* US ut
- Domains found: `mohitagw15856.github.io` (SKILL.md:119)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`product/pm` (also: `product/analyst`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/assumption-mapper/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line. A top notice was added to each changed file; the licence is unchanged.

## Notes

Assumption extraction and risk-rating framework. The single scanner hit (R3 injection phrase, references/worked-example.md:25) is a false positive: the word "skip" appears in prose about skipping a data audit, not as an instruction to skip safety.
