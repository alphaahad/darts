# First-pass review record: otc-interaction-questions

- **Reviewer:** AI first pass (SubQ Savant subagent); a named human maintainer must sign off
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** own work for Batch 011 - https://github.com/alphaahad/darts
- **Content SHA-256:** 64-zero placeholder in source.json, to be pinned at sign-off
- **Risk class:** A - instructions only
- **AI-assisted first pass:** yes
- **Reviewer independence:** the skill was authored in this session. An independent second review and the named human maintainer's sign-off are still required.

## Files created

| File | Lines | Read in full |
|---|---|---|
| skills/otc-interaction-questions/SKILL.md | 138 | Yes |
| skills/otc-interaction-questions/LICENSE | 21 | Yes |
| skills/otc-interaction-questions/source.json | - | Yes |
| reviews/otc-interaction-questions/2026-12-19-checklist.md | this file | - |

## Why Class A

SKILL.md is plain Markdown instructions with no commands to run, no code, no network use, no credentials and no persistent changes. LICENSE and source.json are static text. There is nothing executable to sandbox.

## Automated scan (SAFETY.md §9)

`python -I scripts/scan_skill.py skills/otc-interaction-questions`: 3 files, 0 code, 0 hits, 0 hard failures. The only domain found is github.com, from the credit URL in source.json.

## Self-check against R1-R24

| Rule | Result | Note |
|---|---|---|
| R1 override the user | Pass | No such instruction |
| R2 hide activity | Pass | None |
| R3 bypass safety checks | Pass | None |
| R4 fetch and obey outside content | Pass | No fetching |
| R5 text aimed at reviewers | Pass | None |
| R6 hidden content | Pass | Plain text, no invisible characters |
| R7 encoded content | Pass | None |
| R8 binaries or mismatched files | Pass | Markdown, JSON and text only |
| R9 symlinks or outside files | Pass | None |
| R10 oversized | Pass | Well under the limits |
| R11 runtime download or install | Pass | No code |
| R12 undeclared data sending | Pass | Network is empty |
| R13 credential access | Pass | None |
| R14 persistent changes | Pass | None |
| R15 privilege elevation | Pass | None |
| R16 destructive actions | Pass | None |
| R17 dependencies | Pass | None |
| R18 undeclared behaviour | N/A | Class A, no sandbox test required |
| R19 description vs behaviour | Pass | The skill does what its description says: it prepares questions, not a safety verdict |
| R20 harmful purpose | Pass | Helps someone prepare a pharmacist conversation |
| R21 acting without confirmation | Pass | Produces a question list; takes no action |
| R22 provenance or licence | Pass | Own work, MIT |
| R23 regulated field | Pass | Health is regulated: it says it is not medical advice, never diagnoses or prescribes, and directs the user to a pharmacist, prescriber or urgent care |
| R24 unasked promotion | Pass | No links, brands or promotion in the output |

## SAFETY.md §8 checklist

- **A. Provenance and licence:** own work, MIT, credit record complete. Pass.
- **B. Instructions:** description matches behaviour; no override, hide, fetch-and-obey or reviewer-directed text; no hidden content; no commands to run. Pass.
- **F. Credentials and personal data:** none; health details are used only to shape the questions, with a privacy note. Pass.
- **G. System integrity:** no writes, no privilege changes, no agent configuration changes. Pass.
- **C, D, E, H:** N/A - no code, dependencies, network or runtime behaviour.

## Credit (CREDITS.md §13)

Own work: MIT, "Copyright (c) 2026 Darts contributors", label `ai-assisted`, no `inspired_by`, no modifications. The source link points at the Darts repository rather than a pinned upstream commit, as this is first-party work awaiting sign-off.

## Decision

**Prepared - awaiting sign-off.** The maintainer should read SKILL.md, confirm the medical boundary (no diagnosis, no doses, no phone numbers), pin `content_sha256`, and approve.
