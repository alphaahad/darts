# Review checklist: `technical-spec-template`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/technical-spec-template`)
- **Content SHA-256:** `2811278bf1378f6e223bfbae0abcd5bff811f7f2fbba46ea58238dc9f12bd3f5` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 8649 bytes | yes |
| `references/spec-decisions.md` | 2280 bytes | yes |
| `references/worked-example.md` | 11533 bytes | yes |
| `templates/spec-skeleton.md` | 1109 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings:
- None.
- Domains found: `mohitagw15856.github.io` (SKILL.md:184)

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

`engineering/architecture` (also: `product/pm`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/technical-spec-template/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line. A top notice was added to each changed file; the licence is unchanged.

## Notes

Technical-spec writing framework with decision notes, a worked example and a skeleton. No code, no network.
