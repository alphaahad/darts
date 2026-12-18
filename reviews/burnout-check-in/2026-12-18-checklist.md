# Review checklist: `burnout-check-in`

- **Skill:** Burnout Check-In (`burnout-check-in`)
- **Review stage:** First-pass record - authored original for Batch 010 (Darts contributors), self-check by the author; independent review and human sign-off pending.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** Own work, https://github.com/alphaahad/darts, path `skills/burnout-check-in` (no upstream commit applies).
- **Licence:** MIT (`LICENSE`, "Copyright (c) 2026 Darts contributors"); no NOTICE file.
- **Risk class:** A - instructions only: one Markdown file, no code, no network, no credentials, no persistent changes.
- **AI-assisted first pass:** yes; written with AI assistance and recorded by the same AI pass. Reviewer independence is not claimed here.
- **Verdict:** Prepared - awaiting sign-off

## Files created

| File | Purpose |
|---|---|
| `skills/burnout-check-in/SKILL.md` | The skill instructions. |
| `skills/burnout-check-in/LICENSE` | MIT licence text. |
| `skills/burnout-check-in/source.json` | Credit, capability and review record. |
| `reviews/burnout-check-in/2026-12-18-checklist.md` | This first-pass record. |

## Class A rationale

Markdown instructions only. The skill executes nothing, contacts no service, reads no files on its own, handles no credentials and keeps no state. It guides a reflective conversation and returns a summary and plan. `source.json` declares `executes_code: false`, `network: []`, `filesystem.read: working-folder`, `filesystem.write: none`.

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
| R19 | Description matches behaviour | Pass - check-in, summary and next steps, no diagnosis |
| R20-R21 | No harmful purpose, no unconfirmed transactions or publishing | Pass - none |
| R22 | Provenance and licence | Pass - own work, MIT, recorded in `source.json` |
| R23 | Regulated field (health) | Pass - states it is not a diagnosis or therapy, refuses to prescribe, asks about self-harm directly and points to emergency services or a crisis line for urgent risk |
| R24 | No unasked promotion | Pass - no links, products or referral codes |

## R23 note

Mental health is a regulated market. The skill never diagnoses, never advises on medication, and does not try to handle an acute crisis itself: it names urgent human help and local emergency services. It also avoids minimising, moralising and irreversible life advice, and routes medical causes to a GP.

## Decision

**Prepared - awaiting sign-off.** Approval requires an independent review and the named human maintainer's sign-off.
