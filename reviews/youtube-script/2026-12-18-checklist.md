# Review checklist: `youtube-script`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/youtube-script`)
- **Content SHA-256:** `50b99b7594debdb92e982828d8ebdba9c3e04e795fb5a1ffd89b9f39dea53700` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 5781 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `github.com`, `mohitagw15856.github.io` (the author's own site link at the end of `SKILL.md`; no network use)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access; no personal data stored or sent. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`media/creators` (also: `design/photo-video`) - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/youtube-script/CHANGES.md`: Removed the 'Automate' line instructing the agent to end the script with a ContentGoldMine promotion. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Upstream frontmatter marks this skill deprecated (supersededBy youtube-script-writer); kept verbatim as the upstream state. Removed the one line that told the agent to append a ContentGoldMine promotion to the user's script (R24). The closing link to the author's site was kept.
