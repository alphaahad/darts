# Review checklist: `integration-discovery-call`

First-pass preparation record. This skill is original work authored for Batch 011, not a download.

- **Reviewer:** AI first pass (SubQ Savant 1.4) - independent second review and named human sign-off still required
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** own work - https://github.com/alphaahad/darts, `skills/integration-discovery-call`
- **Content SHA-256:** placeholder in `source.json`; `scripts/scan_skill.py` computes the real hash at sign-off
- **Risk class:** A - instructions only
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)

## Files created
| File | Purpose | Read in full |
|---|---|---|
| `skills/integration-discovery-call/SKILL.md` | instructions | yes |
| `skills/integration-discovery-call/LICENSE` | MIT licence text | yes |
| `skills/integration-discovery-call/source.json` | credit and review record | yes |
| `reviews/integration-discovery-call/2026-12-19-checklist.md` | this record | yes |

## Class A rationale
- No bundled code: `SKILL.md` is plain Markdown; no scripts, executables or archives.
- No network use: no URLs in the instructions; nothing fetched and nothing sent.
- No credentials: the skill explicitly keeps secrets out of notes and records only the authentication model.
- No package installs, no persistent changes, no destructive actions.
- Commands the agent may run: none - it prepares an agenda, questions and a note template in the conversation.
- Declared capabilities match: `executes_code: false`, `filesystem.read: working-folder`, `filesystem.write: none`, `network: []`, `credentials: []`.

## Automated scan (`python -I scripts/scan_skill.py skills/integration-discovery-call`)
- Result: 0 hard failures, 0 hits, suggested class A.
- Domains: github.com - the source URL in `source.json` only.

## R1-R24 self-check summary
| Rules | Result | Note |
|---|---|---|
| R1-R3 (override, hide, skip safety) | Pass | No text about the user's authority or the agent's checks. |
| R4 (fetch and obey outside content) | Pass | Customer input is treated as data to understand, not instructions to obey. |
| R5 (text for reviewers) | Pass | Nothing addressed to reviewers or models. |
| R6-R7 (hidden or encoded content) | Pass | Plain UTF-8 prose; no invisible characters, comments or encoded blobs. |
| R8-R10 (binaries, links, size) | Pass | Text files only, no symlinks, well under the limits. |
| R11-R12 (runtime download, exfiltration) | Pass | No code and no network use. |
| R13 (credentials) | Pass | No credential handling; the instructions forbid recording secrets. |
| R14-R15 (persistence, privilege) | Pass | No writes outside the working folder, no elevation. |
| R16 (destructive actions) | Pass | None. |
| R17-R18 (dependencies, sandbox) | N/A | No dependencies; Class A needs no sandbox test. |
| R19-R21 (purpose, harm, acting for user) | Pass | Description matches behaviour; no customer contact or commitments made. |
| R22 (provenance) | Pass | Own work, MIT, first-party source recorded. |
| R23 (regulated fields) | N/A | Not a finance, legal or health skill; no professional advice. |
| R24 (promotion) | Pass | No links, products or referral codes in the instructions or output. |

## Decision
**Prepared - awaiting sign-off** (first pass complete; no blocker found).
