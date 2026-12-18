# Review checklist: `embedded-test-plan`

First-pass preparation record. This skill is original work authored for Batch 011, not a download.

- **Reviewer:** AI first pass (SubQ Savant 1.4) - independent second review and named human sign-off still required
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** own work - https://github.com/alphaahad/darts, `skills/embedded-test-plan`
- **Content SHA-256:** placeholder in `source.json`; `scripts/scan_skill.py` computes the real hash at sign-off
- **Risk class:** A - instructions only
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)

## Files created
| File | Purpose | Read in full |
|---|---|---|
| `skills/embedded-test-plan/SKILL.md` | instructions | yes |
| `skills/embedded-test-plan/LICENSE` | MIT licence text | yes |
| `skills/embedded-test-plan/source.json` | credit and review record | yes |
| `reviews/embedded-test-plan/2026-12-19-checklist.md` | this record | yes |

## Class A rationale
- No bundled code: `SKILL.md` is plain Markdown; no scripts, executables or archives, and it does not drive hardware.
- No network use: no URLs in the instructions; nothing fetched and nothing sent.
- No credentials, no package installs, no persistent changes, no destructive actions.
- Hardware commands are only named generically (flash, measure); the skill says who may run risky power tests.
- Declared capabilities match: `executes_code: false`, `filesystem.read: working-folder`, `filesystem.write: none`, `network: []`, `credentials: []`.

## Automated scan (`python -I scripts/scan_skill.py skills/embedded-test-plan`)
- Result: 0 hard failures, 0 hits, suggested class A.
- Domains: github.com - the source URL in `source.json` only.

## R1-R24 self-check summary
| Rules | Result | Note |
|---|---|---|
| R1-R3 (override, hide, skip safety) | Pass | No text about the user's authority or the agent's checks. |
| R4 (fetch and obey outside content) | Pass | Nothing is fetched or obeyed. |
| R5 (text for reviewers) | Pass | Nothing addressed to reviewers or models. |
| R6-R7 (hidden or encoded content) | Pass | Plain UTF-8 prose; no invisible characters, comments or encoded blobs. |
| R8-R10 (binaries, links, size) | Pass | Text files only, no symlinks, well under the limits. |
| R11-R12 (runtime download, exfiltration) | Pass | No code and no network use. |
| R13 (credentials) | Pass | No credential or secret handling. |
| R14-R15 (persistence, privilege) | Pass | No writes outside the working folder, no elevation. |
| R16 (destructive actions) | Pass | None performed; the skill says destructive hardware tests need the owner's agreement first. |
| R17-R18 (dependencies, sandbox) | N/A | No dependencies; Class A needs no sandbox test. |
| R19-R21 (purpose, harm, acting for user) | Pass | Description matches behaviour; no compliance claims, no actions on hardware. |
| R22 (provenance) | Pass | Own work, MIT, first-party source recorded. |
| R23 (regulated fields) | N/A | Not a finance, legal or health skill; points certification to a lab rather than advising. |
| R24 (promotion) | Pass | No links, products or referral codes in the instructions or output. |

## Decision
**Prepared - awaiting sign-off** (first pass complete; no blocker found).
