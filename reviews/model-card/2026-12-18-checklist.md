# Review checklist: `model-card`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/model-card`)
- **Content SHA-256:** `f9672cc54b72b2f3c20e6fc5cb5fdf2b46ed2f58a986da2fa9c7b54983d3009d` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4175 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none.
- Domains found:
  - `mohitagw15856.github.io` (SKILL.md:77) - the author's browser-run promo link; a link only, never contacted by the skill

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; licence allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. The author's browser-run promo link is a link only. |
| F. Credentials and personal data | Pass | No credential access, no personal-data collection. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no code, no network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/ml-ai` (also: `data/scientist`) - chosen from the skill's actual content.

## Findings disposition and modifications

None - copied verbatim (`modified: false`). The author's browser-run promo link, where present, is kept as the author wrote it and is not contacted by the skill.

## Notes

Class A documentation guidance. Evaluation-by-slice, baselines and a rollback trigger are required, which is the responsible-AI practice the skill describes.
