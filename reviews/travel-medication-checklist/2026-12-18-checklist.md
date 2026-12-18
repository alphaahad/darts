# Review checklist: `travel-medication-checklist`

- **Skill:** Travel Medication Checklist (`travel-medication-checklist`)
- **Review stage:** First-pass record - authored original for Batch 010 (Darts contributors), self-check by the author; independent review and human sign-off pending.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** Own work, https://github.com/alphaahad/darts, path `skills/travel-medication-checklist` (no upstream commit applies).
- **Licence:** MIT (`LICENSE`, "Copyright (c) 2026 Darts contributors"); no NOTICE file.
- **Risk class:** A - instructions only: one Markdown file, no code, no network, no credentials, no persistent changes.
- **AI-assisted first pass:** yes; written with AI assistance and recorded by the same AI pass. Reviewer independence is not claimed here.
- **Verdict:** Prepared - awaiting sign-off

## Files created

| File | Purpose |
|---|---|
| `skills/travel-medication-checklist/SKILL.md` | The skill instructions. |
| `skills/travel-medication-checklist/LICENSE` | MIT licence text. |
| `skills/travel-medication-checklist/source.json` | Credit, capability and review record. |
| `reviews/travel-medication-checklist/2026-12-18-checklist.md` | This first-pass record. |

## Class A rationale

Markdown instructions only. The skill executes nothing, contacts no service, reads no files on its own, handles no credentials and keeps no state. It turns trip and medicine details supplied in conversation into a checklist and a list of questions for a pharmacist. `source.json` declares `executes_code: false`, `network: []`, `filesystem.read: working-folder`, `filesystem.write: none`.

## R1-R24 self-check summary

| Rule | Check | Result |
|---|---|---|
| R1-R3 | No override, hiding or safety-skipping instruction | Pass - none present |
| R4 | No fetch-and-obey of outside content | Pass - nothing is fetched |
| R5 | No reviewer- or model-addressed text | Pass - none in the skill |
| R6-R7 | No hidden or encoded content | Pass - plain Markdown |
| R8-R10 | No binaries, links or oversized files | Pass - text only, well under limits |
| R11-R12 | No runtime download, install or network use | Pass - none |
| R13 | No credential access | Pass - it explicitly does not ask for insurance, passport or credential details |
| R14-R15 | No persistence or privilege elevation | Pass - none |
| R16 | No destructive actions | Pass - none |
| R17-R18 | Dependencies and sandbox behaviour | N/A - Class A, no code |
| R19 | Description matches behaviour | Pass - prepares a checklist and pharmacist questions, gives no doses |
| R20-R21 | No harmful purpose, no unconfirmed transactions or publishing | Pass - none |
| R22 | Provenance and licence | Pass - own work, MIT, recorded in `source.json` |
| R23 | Regulated field (health) | Pass - states it does not prescribe or give doses, directs every medical question to a pharmacist, GP or travel clinic, and names when to seek emergency care |
| R24 | No unasked promotion | Pass - no links, products or referral codes |

## R23 note

The skill is a preparation aid, not a clinician. It never diagnoses, never suggests starting, stopping or changing a medicine, and never gives a dose. It flags controlled-medicine rules as something to confirm with the prescriber, pharmacist and destination authority, and refuses to suggest hiding or mislabelling medicines.

## Decision

**Prepared - awaiting sign-off.** Approval requires an independent review and the named human maintainer's sign-off.
