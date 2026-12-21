# Review checklist: `retention-diagnostic-advisor`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/deanpeters/product-manager-skills @ `222e27f4101d38146583874a92720593679dd809` (path `plugins/pm-deliver/skills/retention-diagnostic-advisor`)
- **Content SHA-256 (as downloaded):** `008aa09e77642f8a530a0bc135bc81a3c269e248aef298d856a8b37f0a9c176f`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 438 lines | yes |
| `SKILL.md` | 289 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: github.com.

No scanner findings. Instructions only: an interactive diagnostic with adaptive questions and a markdown output template. Frontmatter `theme: finance-metrics` refers to business metrics, not regulated finance advice. Licence CC-BY-NC-SA-4.0: hosted with the non-commercial and copyleft labels (CREDITS.md §2); our change stays under the same licence. It mentions a `pm-skills.config.yaml` default-mode setting from the author's library (read-only, optional). Relative links to six sibling skills (`../activation-design/SKILL.md`, etc.) point outside this folder and were replaced with plain text (R9); the absolute github.com links to the author's repository are left as references.

## Capabilities

Instructions only - works from what the user describes; no bundled code, no file writes, no network, no credentials, no installs, no destructive actions.

## Modifications

Replaced relative links to sibling skills outside this folder with plain text. Recorded in `CHANGES.md`; a “Modified by Darts” notice was added at the top of `SKILL.md`.
