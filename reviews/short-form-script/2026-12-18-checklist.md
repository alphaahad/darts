# Review checklist: `short-form-script`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/short-form-script`)
- **Content SHA-256:** `f7fd8106bc44e277885d6839ec18f66e84800bb6fa96c99f90fcb3d242ec9e08` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off


## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 3449 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: R11 shell-pattern (`SKILL.md:70`, soft): npx runs a package from the registry: Install only this skill: `npx pm-claude-skills add --skills short-form-script`
- Domains found: `github.com` (SKILL.md:46); `mohitagw15856.github.io` (SKILL.md:72)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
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

`design/photo-video` (also: `marketing/content`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/short-form-script/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line; Replaced a wiki-style link to another skill with plain text: `creator-brand-kit`; Removed the instruction to append a ContentGoldMine promotional line to the output; Removed the unpinned `npx pm-claude-skills` install line.
A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Short-video script writer. Fixed: removed the unpinned npx install line (R11), the ContentGoldMine promotional output line (R24), a wiki link to a sibling skill (R9) and the browser promo line.
