# Review checklist: `content-repurposing`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ScrapeCreators/social-media-research-skills @ `20905eda7cf7f77c806479e74f0cc7f98be41258` (path `skills/content-repurposing`)
- **Content SHA-256:** `4a770a2a8942ea15ae54b8c3b72f90323c0669ae9a01c820f08365c59a74e350`
- **Licence:** MIT (`LICENSE`, copied verbatim; no NOTICE upstream)
- **Labels:** none
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 | yes |
| `SKILL.md` | 2253 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `scrapecreators.com` (the service the skill is built around) and `github.com` (the repository URL in the frontmatter).
- Prepared-folder re-scan: unchanged content hash, 0 hard failure(s), same findings as intake.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream repo is active and not a fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None bundled. |
| E. Network | Pass | Class C: the ScrapeCreators service is declared and needed for the task, over HTTPS, with no telemetry. |
| F. Credentials and personal data | Pass | `SCRAPECREATORS_API_KEY` is the one declared, user-supplied environment variable; it is never written to disk or logs by the skill. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `working-folder` - network `["scrapecreators.com"]` - credentials `["SCRAPECREATORS_API_KEY"]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`marketing/content` (also: `marketing/social`)

## Findings disposition and modifications

None - copied verbatim, `modified: false`.

## Notes

Same upstream and same credential pattern as `creator-profile-teardown`, already hosted as Class C. The skill only rewrites and attributes source material; it warns against plagiarism.

**Sandbox: pending (sign-off prep). Second review: pending.**
