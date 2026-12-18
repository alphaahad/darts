# Review checklist: `what-if-oracle`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/what-if-oracle`)
- **Content SHA-256:** `28c4ee412f6b2abadc9d5529fc46338cf72bf094658f9246b5071cdd738b8b21` (from the automated scan; unchanged by the copy)
- **Licence:** CC-BY-NC-SA-4.0 per the skill's own frontmatter and licence section (non-commercial, share-alike); the folder's `LICENSE.md` is the K-Dense MIT repo licence, kept verbatim
- **Labels:** non-commercial, copyleft
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE.md` | 1068 bytes | yes |
| `SKILL.md` | 11817 bytes | yes |
| `references/scenario-templates.md` | 8238 bytes | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `creativecommons.org` (text link in the licence section); `doi.org` (text link to a preprint DOI); `github.com` (text links to upstream repositories and the tools registry); `miguelhernan.org` (text link to the Causal Inference book); `www.gov.uk` (text link to the Futures Toolkit); `www.ipcc.ch` (text link to IPCC uncertainty guidance); `zenodo.org` (text links to preprint records)
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; CC-BY-NC-SA-4.0 per the skill's own frontmatter and licence section allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use; any URLs are text links. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`education/researchers` (also: `science-eng/lab`)

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

Licence: the skill's own frontmatter and its 'License and adaptation' section declare CC BY-NC-SA 4.0 (© Ashraf Hussein Kahoush / AHK Strategies, adapted from ashrafkahoush-ux/claude-consciousness-skills); the LICENSE.md shipped in the folder is the K-Dense repo-root MIT text. Per CREDITS.md section 2 the skill's own files' licence wins, so the record says CC-BY-NC-SA-4.0 with non-commercial and copyleft labels; LICENSE.md is kept verbatim. Non-commercial hosting is allowed for this collection, with the label shown. No changes were needed, so the skill is copied verbatim (`modified: false`).
