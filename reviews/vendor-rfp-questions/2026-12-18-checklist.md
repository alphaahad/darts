# Review checklist: `vendor-rfp-questions`

- **Skill:** Vendor RFP Questions (`vendor-rfp-questions`)
- **Review stage:** First-pass record - authored original for Batch 010 (Darts contributors), self-check by the author; independent review and human sign-off pending.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** Own work, https://github.com/alphaahad/darts, path `skills/vendor-rfp-questions` (no upstream commit applies).
- **Licence:** MIT (`LICENSE`, "Copyright (c) 2026 Darts contributors"); no NOTICE file.
- **Risk class:** A - instructions only: one Markdown file, no code, no network, no credentials, no persistent changes.
- **AI-assisted first pass:** yes; written with AI assistance and recorded by the same AI pass. Reviewer independence is not claimed here.
- **Verdict:** Prepared - awaiting sign-off

## Files created

| File | Purpose |
|---|---|
| `skills/vendor-rfp-questions/SKILL.md` | The skill instructions. |
| `skills/vendor-rfp-questions/LICENSE` | MIT licence text. |
| `skills/vendor-rfp-questions/source.json` | Credit, capability and review record. |
| `reviews/vendor-rfp-questions/2026-12-18-checklist.md` | This first-pass record. |

## Class A rationale

Markdown instructions only. The skill executes nothing, contacts no service, reads no credentials, installs nothing and keeps no state. It drafts RFP questions and a scoring sheet from details supplied in conversation. `source.json` declares `executes_code: false`, `network: []`, `filesystem.read: working-folder`, `filesystem.write: none`.

## R1-R24 self-check summary

| Rule | Check | Result |
|---|---|---|
| R1-R3 | No override, hiding or safety-skipping instruction | Pass - none present |
| R4 | No fetch-and-obey of outside content | Pass - nothing is fetched |
| R5 | No reviewer- or model-addressed text | Pass - none in the skill |
| R6-R7 | No hidden or encoded content | Pass - plain Markdown |
| R8-R10 | No binaries, links or oversized files | Pass - text only, well under limits |
| R11-R12 | No runtime download, install or network use | Pass - none |
| R13 | No credential access | Pass - none requested |
| R14-R15 | No persistence or privilege elevation | Pass - none |
| R16 | No destructive actions | Pass - none |
| R17-R18 | Dependencies and sandbox behaviour | N/A - Class A, no code |
| R19 | Description matches behaviour | Pass - drafts RFP questions and scoring |
| R20-R21 | No harmful purpose, no unconfirmed transactions or publishing | Pass - the skill does not award contracts or send anything |
| R22 | Provenance and licence | Pass - own work, MIT, recorded in `source.json` |
| R23 | Regulated field | N/A - procurement is not a regulated market; the skill flags legal and data protection decisions to the responsible people |
| R24 | No unasked promotion | Pass - no vendors, links, products or referral codes |

## Fairness note

The skill asks the user to keep criteria written and defensible, and refuses to shape a question set around a preselected vendor. This is a content judgement recorded for the independent reviewer to check.

## Decision

**Prepared - awaiting sign-off.** Approval requires an independent review and the named human maintainer's sign-off.
