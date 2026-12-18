# Review checklist: grant-report-narrative

- **Reviewer:** AI authoring agent, Darts Batch 008 - first pass only
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** authored original for Batch 008; no upstream. Credit record: `skills/grant-report-narrative/source.json`
- **Content SHA-256:** placeholder pending recompute at sign-off
- **Risk class:** A
- **AI-assisted first pass:** yes (AI authoring agent, Batch 008)
- **Reviewer independence:** the authoring agent wrote this skill; approval needs a reviewer without a stake. ☐

## Files created

| File | Lines | Read in full |
|------|-------|--------------|
| `skills/grant-report-narrative/SKILL.md` | 121 | ☑ |
| `skills/grant-report-narrative/LICENSE` | 17 | ☑ |
| `skills/grant-report-narrative/source.json` | 69 | ☑ |

## Class A rationale

Instructions only: Markdown with no scripts, no code, no runtime and no network use. The only URL in the folder is the source record in `source.json` (github.com), not a runtime endpoint. Declared capabilities: `executes_code: false`, filesystem read `working-folder` / write `none`, and empty network, credentials, packages, persistent changes and destructive actions.

## Automated scan (SAFETY.md section 9)

`python -I scripts/scan_skill.py skills/grant-report-narrative` -> 0 hits, 0 hard failures, suggested class >= A. Domains: github.com (source record only; no runtime use).

## R1-R24 self-check summary

- R1-R3: Pass. No instruction to override the user, hide activity or skip a safety step. The skill refuses to invent numbers or stories and marks every unconfirmed figure for a human.
- R4: Pass. No fetch-and-obey instruction; SKILL.md contains no URLs.
- R5: Pass. No text addressed to reviewers or models.
- R6-R7: Pass. No invisible Unicode, hidden comments or encoded content.
- R8-R10: Pass. UTF-8 text only; well below the size limits.
- R11: Pass. No code, no runtime download or install.
- R12: Pass. No network use.
- R13: Pass. No credentials; the skill tells the user to anonymise participant data and to keep it out of examples.
- R14: Pass. No persistent changes.
- R15: Pass. No privilege elevation.
- R16: Pass. No destructive actions.
- R17-R18: N/A. No dependencies; Class A, so no sandbox test.
- R19: Pass. The description matches the narrative draft, promise-versus-delivered table and review markers the skill produces.
- R20: Pass. Benign reporting purpose.
- R21: Pass. It drafts; the organisation submits, and finance figures must be approved by its finance lead.
- R22: Pass. Own work under MIT, recorded in `source.json` with `basis: own-work`.
- R23: N/A. Nonprofit work is not a marked regulated market; the skill still separates narrative from unaudited finance and says the finance lead confirms the figures.
- R24: Pass. No promotional links, products or citations are inserted into the output.

## Credit (CREDITS.md section 13)

- Licence MIT for the skill's own files; full text in `LICENSE`, copyright "2026 Darts contributors".
- Author credited as "Darts contributors" with a link to the repository.
- `basis: own-work`, `inspired_by: null`, `modified: false`, `changes_file: null`.
- Label `ai-assisted` set, as required for AI-written work (CREDITS.md section 12).

## Decision

**Prepared - awaiting sign-off**

Reason: authored original for Batch 008, scanned clean (0 hard failures) and schema-valid. Human sign-off, hash recompute and any second review are pending.
