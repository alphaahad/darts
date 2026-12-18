# Review checklist: `react-native`

- **Skill:** Zoom Meeting SDK for React Native (`react-native`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/meeting-sdk/react-native`, retrieved 2026-12-19)
- **Content SHA-256:** `fe4565a3b5a22832bfc260110bd5e28392715bad63d95d902ecea2dfbaefbb53` (from the automated scan; it hashes the downloaded folder before any Darts edits)
- **Licence:** Apache-2.0 (`LICENSE` copied verbatim; copyright: no copyright line in the licence file)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 19 - read as untrusted data; nothing was run, imported or installed.
- **Category (final):** primary `engineering/mobile`, also `["engineering/fullstack"]`; audience `["professional"]`, level `intermediate`, task `["build", "learn"]`.
- **Capabilities:** `executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`
- **Modifications:** Modified - see `skills/react-native/CHANGES.md`: replaced links to files outside the skill folder with plain text (R9); a top notice was added to each changed file.
- **Sandbox:** not required (Class A). Second review: not required.

## Files read

| File | Bytes | Read in full |
|---|---|---|
| `LICENSE` | 11607 | yes |
| `RUNBOOK.md` | 2402 | yes |
| `SKILL.md` | 3883 | yes |
| `concepts/architecture.md` | 581 | yes |
| `concepts/auth-and-token-model.md` | 514 | yes |
| `concepts/high-level-scenarios.md` | 932 | yes |
| `concepts/lifecycle-workflow.md` | 615 | yes |
| `examples/join-meeting-pattern.md` | 415 | yes |
| `examples/provider-hook-pattern.md` | 332 | yes |
| `examples/setup-guide.md` | 1150 | yes |
| `examples/start-meeting-pattern.md` | 368 | yes |
| `references/android-setup.md` | 434 | yes |
| `references/ios-setup.md` | 394 | yes |
| `references/native-bridge-notes.md` | 621 | yes |
| `references/official-sources.md` | 703 | yes |
| `references/wrapper-api.md` | 802 | yes |
| `troubleshooting/common-issues.md` | 691 | yes |
| `troubleshooting/deprecated-and-contradictions.md` | 1439 | yes |
| `troubleshooting/version-drift.md` | 758 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0 (scanner suggested minimum class: A).
- Soft findings and their disposition:
  - `R11` shell-pattern - `examples/setup-guide.md` line 6: `npm install @zoom/meetingsdk-react-native` in `examples/setup-guide.md` is a documentation step for the developer's own app. The skill bundles no code and installs nothing itself; version pinning belongs to the developer's package.json. `installs_packages: []`. Not a rejection.
- Domains found:
  - `developers.zoom.us` - Zoom documentation link.
  - `github.com` - sample-repository links.
  - `marketplacefront.zoom.us` - Zoom SDK reference link.
  - `www.apache.org` - only the Apache licence URL inside `LICENSE` - no network use.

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

Reference docs for the Zoom Meeting SDK wrapper. Snippets only (TSX, gradle, podfile); nothing is bundled or executed by the skill.

**Human sign-off:** pending (named maintainer required).
