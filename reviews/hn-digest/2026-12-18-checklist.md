# Review checklist: `hn-digest`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/hn-digest`)
- **Content SHA-256:** `5a3835c1b7758139d3de0cd3f2165545b28b51531d147c3444606e8c48d09751` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 4648 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none.
- Domains found:
  - `hacker-news.firebaseio.com` (SKILL.md:26, SKILL.md:26) - the keyless Hacker News Firebase API the skill reads (HTTPS, GET only)
  - `hn.algolia.com` (SKILL.md:27, SKILL.md:27) - the keyless Algolia HN search API the skill reads (HTTPS, GET only)
  - `mohitagw15856.github.io` (SKILL.md:69) - the author's browser-run promo link; a link only, never contacted by the skill

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; licence allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | Pass | `hacker-news.firebaseio.com`, `hn.algolia.com` only (HTTPS, read-only GETs), declared and needed for the task. No telemetry. |
| F. Credentials and personal data | Pass | No credential access, no personal-data collection. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending sandbox | Class C - sandbox test and second review happen at sign-off. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `["hacker-news.firebaseio.com", "hn.algolia.com"]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`media/journalism` (also: `everyday/digital-help`) - chosen from the skill's actual content.

## Findings disposition and modifications

None - copied verbatim (`modified: false`). The author's browser-run promo link, where present, is kept as the author wrote it and is not contacted by the skill.

## Notes

Class C: two read-only, keyless GET APIs. The skill's only commands are curl reads; no writes, no credentials, no destructive actions.
