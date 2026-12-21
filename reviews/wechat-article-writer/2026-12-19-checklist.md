# Review checklist: `wechat-article-writer`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ricky-theseus/daisywriter @ `afbc34234ee3a6794a6de6886fb85e54f3a97b5a` (path `skills/wechat-article-writer`)
- **Content SHA-256:** `5098f0526af9f5eaa96c9e2d07298ae94f70c1b04d06b639acf37b4dc5fa1d46`
- **Licence:** GPL-3.0-only (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** copyleft
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 33447 | yes |
| `SKILL.md` | 3046 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `fsf.org` and `www.gnu.org`, only inside the GPL licence text.
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; GPL-3.0-only allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use in the skill; the agent only writes local HTML and tells the user how to paste it into the WeChat editor. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`marketing/content` (also: `marketing/social`)

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

Strong copyleft (GPL-3.0-only), labelled `copyleft` so users know changes must stay under the same licence. No code, no network use, no credentials: the skill is a writing and layout workflow in Chinese for WeChat official-account articles.
