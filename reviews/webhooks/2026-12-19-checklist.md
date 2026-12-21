# Review checklist: `webhooks`

- **Skill:** Zoom Webhooks (`webhooks`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/webhooks`, retrieved 2026-12-19)
- **Content SHA-256:** `7813c9166e942c6a4d9c4bfaac7ae479f81aabdc2a4610b7e2babe3eeb6ac92e` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** Apache-2.0 (`LICENSE` copied verbatim; copyright: no copyright line in the licence file)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 9 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `engineering/backend`, also `["engineering/fde"]`; audience `["professional"]`, level `intermediate`, task `["build", "check"]`.
- **Capabilities:** `executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** Modified - see `skills/webhooks/CHANGES.md`: replaced links to files outside the skill folder with plain text (R9); a top notice was added to each changed file.
- **Sandbox:** not required (Class A). Second review: not required.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 11607 | yes |
| `RUNBOOK.md` | 2622 | yes |
| `SKILL.md` | 5122 | yes |
| `references/environment-variables.md` | 642 | yes |
| `references/events.md` | 1974 | yes |
| `references/signature-verification.md` | 161 | yes |
| `references/subscriptions.md` | 7409 | yes |
| `references/verification.md` | 2202 | yes |
| `troubleshooting/common-issues.md` | 1185 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: A).
- Soft findings and their disposition:
  - `R13` credential-path - `SKILL.md` line 117: Text about the developer's own `.env` keys for webhook signature verification - no credential is read by the skill. `credentials: []`. Not a rejection.
  - `R13` credential-path - `references/environment-variables.md` line 3: Text about the developer's own `.env` keys for webhook signature verification - no credential is read by the skill. `credentials: []`. Not a rejection.
- Domains found:
  - `api.zoom.us` - Zoom REST API inside sample code / runbook probes.
  - `developers.zoom.us` - Zoom documentation link.
  - `devforum.zoom.us` - developer forum link.
  - `github.com` - sample-repository links.
  - `marketplace.zoom.us` - Zoom Marketplace setup step for the developer.
  - `ngrok.com` - testing tip for local development.
  - `www.apache.org` - only the Apache licence URL inside `LICENSE` - no network use.
  - `your-domain.example` - placeholder host in runbook commands.
  - `your-server.com` - placeholder host in subscription examples.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; `LICENSE` copied verbatim; author Anthropic credited with a link. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A - no bundled code. |
| D. Dependencies | N/A - none bundled. |
| E. Network | N/A - no network use; the links in the docs are references, not calls. |
| F. Credentials and personal data | Pass | No credential store, key or browser data access; no personal data collected beyond the user's own inputs. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | N/A - Class A. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Notes

Reference docs for Zoom webhooks; the JavaScript is sample code for the developer's own service.

**Human sign-off:** pending (named maintainer required).

## Re-grade, 2026-12-21

Re-graded under the 2026-12-21 rule (network through the agent's own tools): kept **Class A**. The matches are documentation or code examples for the user's own application, or local commands; the agent does not change remote state or use user credentials as part of the skill.
