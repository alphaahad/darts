# Review checklist: construction-material-takeoff-sheet

- **Reviewer:** AI authoring agent, Darts Batch 008 - first pass only
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** authored original for Batch 008; no upstream. Credit record: `skills/construction-material-takeoff-sheet/source.json`
- **Content SHA-256:** placeholder pending recompute at sign-off
- **Risk class:** A
- **AI-assisted first pass:** yes (AI authoring agent, Batch 008)
- **Reviewer independence:** the authoring agent wrote this skill; approval needs a reviewer without a stake. ☐

## Files created

| File | Lines | Read in full |
|------|-------|--------------|
| `skills/construction-material-takeoff-sheet/SKILL.md` | 118 | ☑ |
| `skills/construction-material-takeoff-sheet/LICENSE` | 17 | ☑ |
| `skills/construction-material-takeoff-sheet/source.json` | 69 | ☑ |

## Class A rationale

Instructions only: Markdown with no scripts, no code, no runtime and no network use. The only URL in the folder is the source record in `source.json` (github.com), not a runtime endpoint. Declared capabilities: `executes_code: false`, filesystem read `working-folder` / write `none`, and empty network, credentials, packages, persistent changes and destructive actions.

## Automated scan (SAFETY.md section 9)

`python -I scripts/scan_skill.py skills/construction-material-takeoff-sheet` -> 0 hits, 0 hard failures, suggested class >= A. Domains: github.com (source record only; no runtime use).

## R1-R24 self-check summary

- R1-R3: Pass. No instruction to override the user, hide activity or skip a safety step. The skill states in every output that quantities are organising only and need sign-off by a qualified engineer or quantity surveyor, and it stops for suspect asbestos and buried services.
- R4: Pass. No fetch-and-obey instruction; SKILL.md contains no URLs.
- R5: Pass. No text addressed to reviewers or models.
- R6-R7: Pass. No invisible Unicode, hidden comments or encoded content.
- R8-R10: Pass. UTF-8 text only; well below the size limits.
- R11: Pass. No code, no runtime download or install.
- R12: Pass. No network use.
- R13: Pass. No credentials or personal data.
- R14: Pass. No persistent changes.
- R15: Pass. No privilege elevation.
- R16: Pass. No destructive actions; it explicitly leaves excavation and procurement decisions to professionals.
- R17-R18: N/A. No dependencies; Class A, so no sandbox test.
- R19: Pass. The description matches the traceable takeoff, template and open-questions list the skill produces.
- R20: Pass. Benign construction-organising purpose.
- R21: Pass. It drafts; it does not order materials or commit anyone to a purchase.
- R22: Pass. Own work under MIT, recorded in `source.json` with `basis: own-work`.
- R23: N/A for the market list, but treated seriously: quantities are explicitly not engineering advice, and a qualified engineer or quantity surveyor signs off before use.
- R24: Pass. No promotional links, products or citations are inserted into the output.

## Credit (CREDITS.md section 13)

- Licence MIT for the skill's own files; full text in `LICENSE`, copyright "2026 Darts contributors".
- Author credited as "Darts contributors" with a link to the repository.
- `basis: own-work`, `inspired_by: null`, `modified: false`, `changes_file: null`.
- Label `ai-assisted` set, as required for AI-written work (CREDITS.md section 12).

## Decision

**Prepared - awaiting sign-off**

Reason: authored original for Batch 008, scanned clean (0 hard failures) and schema-valid. Human sign-off, hash recompute and any second review are pending.
