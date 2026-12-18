# Review checklist: `earthquake-watch`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/earthquake-watch`)
- **Content SHA-256:** `f8957814c2bdca0658fba13b6b23c6a947dcce5de18efc8a6872efc6f2e2c4b0` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4982 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none.
- Domains found:
  - `earthquake.usgs.gov` (SKILL.md:26, SKILL.md:27) - the keyless USGS real-time feed and query API the skill reads (HTTPS, GET only)
  - `mohitagw15856.github.io` (SKILL.md:69) - the author's browser-run promo link; a link only, never contacted by the skill

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; licence allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | Pass | `earthquake.usgs.gov` only (HTTPS, read-only GETs), declared and needed for the task. No telemetry. |
| F. Credentials and personal data | Pass | No credential access, no personal-data collection. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending sandbox | Class C - sandbox test and second review happen at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `["earthquake.usgs.gov"]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`science-eng/environment` (also: `everyday/digital-help`) - chosen from the skill's actual content.

## Findings disposition and modifications

None - copied verbatim (`modified: false`). The author's browser-run promo link, where present, is kept as the author wrote it and is not contacted by the skill.

## Notes

Class C: read-only curl of the USGS feeds. Safety-shaped questions are routed to official agencies instead of answered, which is the correct boundary for seismic risk.
