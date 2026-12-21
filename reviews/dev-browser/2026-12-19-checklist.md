# Review checklist: `dev-browser`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/sawyerhood/dev-browser @ `520ba5cb4fa2856a501376cd8a62fe54a6576549` (path `skills/dev-browser`)
- **Content SHA-256:** `1534943ae9a5535d30eb68b4affe0f3c45d495217b720c123f6e261ecaaebf3f (prepared folder, recomputed after the edit; the intake scan hash was a85d9c5934779ee07c9e28cbf603b559ada7455faca71a8b06956dd5f4cdbaf4)`
- **Licence:** MIT (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1068 | yes |
| `SKILL.md` | 2139 | yes |
| `CHANGES.md` | 710 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none after the edit.
- Domains found: `example.com` (the example navigation target) and `github.com` (the original link in the change notice).
- Prepared-folder re-scan: 0 hard failure(s), 0 soft findings.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | Browsing user-named sites is the task itself, driven by the agent's browser CLI; no fixed service domain is declared, matching the existing browser skills (`browserstack`, `playwright-cli-pointer`) hosted as Class A. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/qa` (also: `engineering/frontend`)

## Findings disposition and modifications

Modified (MIT allows it): removed the unpinned global install; the CLI must be pre-installed at an exact version and the Chrome download needs the user's agreement - SAFETY.md R11. See `CHANGES.md`; the file carries a top notice.

## Notes

Instructions for driving a real Chrome through the dev-browser CLI with short Puppeteer scripts. No bundled code; nothing is installed by the skill any more.
