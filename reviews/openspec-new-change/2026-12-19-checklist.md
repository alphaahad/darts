# Review checklist: `openspec-new-change`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/rpamis/comet @ `65756a0a0a6342585e879cc0eff5da4e9bcc803a` (path `eval/local/skills/benchmarks/dependency/openspec/openspec-new-change`)
- **Content SHA-256:** `69e5d92616213062e60a2fc76a7c7e8122b92fa3580c492eaeb079864d0ad428`
- **Licence:** MIT (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1063 | yes |
| `SKILL.md` | 2880 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: none.
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use; the openspec CLI runs locally. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `working-folder` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/architecture` (also: `product/pm`)

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

Creates a change scaffold under `openspec/changes/` in the working folder and stops before writing any artifact. The openspec CLI is a prerequisite supplied by the user, not installed by the skill.
