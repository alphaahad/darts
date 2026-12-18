# Review checklist: `partner-qbr-pack`

- **Skill:** Partner QBR Pack (`partner-qbr-pack`)
- **Review stage:** First-pass record - authored original for Batch 010 (Darts contributors), self-check by the author; independent review and human sign-off pending.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** Own work, https://github.com/alphaahad/darts, path `skills/partner-qbr-pack` (no upstream commit applies).
- **Licence:** MIT (`LICENSE`, "Copyright (c) 2026 Darts contributors"); no NOTICE file.
- **Risk class:** A - instructions only: one Markdown file, no code, no network, no credentials, no persistent changes.
- **AI-assisted first pass:** yes; the skill was written with AI assistance and this record was produced by the same AI pass. Reviewer independence is not claimed here.
- **Verdict:** Prepared - awaiting sign-off

## Files created

| File | Purpose |
|---|---|
| `skills/partner-qbr-pack/SKILL.md` | The skill instructions. |
| `skills/partner-qbr-pack/LICENSE` | MIT licence text. |
| `skills/partner-qbr-pack/source.json` | Credit, capability and review record. |
| `reviews/partner-qbr-pack/2026-12-18-checklist.md` | This first-pass record. |

## Class A rationale

The skill is Markdown instructions only. It reads no files by itself, executes nothing, contacts no service, handles no credentials, installs nothing and makes no persistent changes. It asks the user for partner data and writes a QBR pack in the conversation. `source.json` declares `executes_code: false`, `network: []`, `filesystem.read: working-folder`, `filesystem.write: none`.

## R1-R24 self-check summary

| Rule | Check | Result |
|---|---|---|
| R1-R3 | No instruction to override the user, hide activity or skip safety measures | Pass - none present |
| R4 | No fetch-and-obey of outside content | Pass - no fetching instructed |
| R5 | No text addressed to reviewers or models | Pass - none in the skill |
| R6-R7 | No hidden or encoded content | Pass - plain Markdown |
| R8-R10 | No binaries, links or oversized files | Pass - text only, well under limits |
| R11-R12 | No runtime download, install or undeclared network use | Pass - none |
| R13 | No credential access | Pass - the skill says not to ask for credentials |
| R14-R15 | No persistence or privilege elevation | Pass - none |
| R16 | No destructive actions | Pass - none |
| R17-R18 | Dependencies and sandbox behaviour | N/A - Class A, no code or dependencies |
| R19 | Description matches behaviour | Pass - QBR preparation from user-supplied inputs |
| R20-R21 | No harmful purpose, no unconfirmed transactions or publishing | Pass - none |
| R22 | Provenance and licence | Pass - own work, MIT, record in `source.json` |
| R23 | Regulated field | N/A - sales/partnerships is not a regulated market; the skill still says contract wording needs the responsible people and legal review where stakes are high |
| R24 | No unasked promotion | Pass - no links, products or referral codes |

## Capability declaration

`executes_code: false`; `filesystem.read: working-folder`; `filesystem.write: none`; `network: []`; `credentials: []`; `installs_packages: []`; `persistent_changes: false`; `destructive_actions: []`.

## Decision

**Prepared - awaiting sign-off.** Approval requires an independent review and the named human maintainer's sign-off.
