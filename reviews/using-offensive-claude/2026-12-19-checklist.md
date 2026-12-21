# Review checklist: `using-offensive-claude`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/hypnguyen1209/offensive-claude @ `7baa2fdea777f638a63b8a7071ef973881bdbfcc` (path `skills/using-offensive-claude`)
- **Content SHA-256:** `58cdf9b4a3bf2a31784d0ffa785905e390506c822a60ee42d4baa11c21865920`
- **Licence:** MIT (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1072 | yes |
| `SKILL.md` | 5931 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: 2 soft findings (R14, shell-pattern), both false positives - see below.
- Domains found: none.
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use in this routing skill. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | No code, so no sandbox test is needed. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/security`

## Findings disposition and modifications

None - copied verbatim, `modified: false`. The two R14 hits only match the string `CLAUDE.md` (line 25 lists it as a source of user instructions; line 87 says the repo `CLAUDE.md` is not in context). Neither changes agent configuration, hooks or permissions.

## Notes

Entry-point/router for an offensive-security skill family. It is scoped to prior written authorization (`scope.json`), requires evidence before `[CONFIRMED]` findings and states OPSEC costs before outward actions; it does not itself attack anything. Skill family written for authorized engagements.
