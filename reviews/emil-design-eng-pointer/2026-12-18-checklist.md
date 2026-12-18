# Review checklist: `emil-design-eng-pointer`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/emil-design-eng-pointer`)
- **Content SHA-256:** `6c7b2a8689e4abfc345ea524da8aa1e855ae225f196fdef0f3879ab0ac4e70e5` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off


## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4038 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: R11 shell-pattern (`SKILL.md:40`, soft): npx runs a package from the registry: npx skills@latest add emilkowalski/skills
- Domains found: `github.com` (SKILL.md:67, SKILL.md:89); `mohitagw15856.github.io` (SKILL.md:91)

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

`design/motion` (also: `engineering/frontend`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/emil-design-eng-pointer/CHANGES.md`: Removed the author's "Run this skill in your browser" promotional line; Replaced the unpinned `npx skills@latest` install command with an instruction to install from the upstream repository at a pinned version or commit.
A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Pointer skill with no upstream content. The unpinned `npx skills@latest` install command was replaced with upstream-repository installation at a pinned version/commit (R11); browser promo line removed.
