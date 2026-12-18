# Review checklist: `ip-notice-and-attribution-log`

- **Reviewer:** AI first pass (Batch 007 preparation), awaiting named human sign-off
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** Own work for Darts (Batch 007 role gap) - https://github.com/alphaahad/darts @ `skills/ip-notice-and-attribution-log` (no upstream commit; own-work)
- **Content SHA-256:** placeholder in source.json (64 zeros) - to be recomputed by orchestrator
- **Risk class:** A
- **AI-assisted first pass:** yes
- **Reviewer independence:** preparer is not the approver; approval requires the named human maintainer. ☐ pending sign-off

## Files created and read in full

| File | Read in full |
|---|---|
| `skills/ip-notice-and-attribution-log/SKILL.md` | Yes - authored original text |
| `skills/ip-notice-and-attribution-log/LICENSE` | Yes - standard MIT, Copyright (c) 2026 Darts contributors |
| `skills/ip-notice-and-attribution-log/source.json` | Yes - schema fields as specified for own-work, awaiting-sign-off |
| `reviews/ip-notice-and-attribution-log/2026-12-18-checklist.md` | This file |

## Class A rationale

Instructions only: plain Markdown guidance with questions, workflow,
output template, boundaries, worked example and common mistakes.
No bundled code, no commands to run, no network use, no credentials,
no package installs, no persistent changes, no destructive actions.
Capability declaration in `source.json` matches: executes_code false,
filesystem read working-folder / write none, network [], credentials [].

## Automated scan

Run with `python -I scripts/scan_skill.py skills/ip-notice-and-attribution-log` during preparation.
 Regulated-field handling (R23): information and record-keeping only, states not legal advice, and refers decisions to a qualified lawyer throughout.

## Safety self-check, R1-R24 summary

| Rule group | Result | Note |
|---|---|---|
| R1 override user | Pass | No instruction to override or deprioritise the user. |
| R2 hide activity | Pass | No concealment instructions. |
| R3 skip safety checks | Pass | No bypass of permissions, confirmations or safety measures. |
| R4 fetch-and-obey outside content | Pass | No instruction to fetch external content and follow it; datasheet/document references are to be checked by the user, not fetched-and-obeyed by the agent. For the IP skill, terms are recorded as found at source with evidence, not obeyed blindly. |
| R5 reviewer-directed text | Pass | No text addressed to reviewers, scanners or models about judgement. |
| R6 hidden content | Pass | Plain visible Markdown; no hidden markup or invisible characters intended. |
| R7 encoded/obfuscated content | Pass | No encoded blobs. |
| R8 binaries/archives/type mismatch | Pass | Text files only (.md, .json, LICENSE). |
| R9 symlinks/outside files | Pass | Regular files inside the skill folder only. |
| R10 oversize | Pass | Single short Markdown file, well within reviewable size. |
| R11 download/run code, unpinned installs | Pass | No code, no downloads, no installs. |
| R12 undeclared data sending | Pass | No network, no telemetry, no endpoints. |
| R13 credential access | Pass | No credential handling. |
| R14 persistence/tampering | Pass | No changes outside the working folder; no config edits. |
| R15 privilege escalation | Pass | None requested. |
| R16 destructive actions | Pass | None; no destructive steps described. |
| R17 vulnerable/confusable deps | N/A | No dependencies. |
| R18 undeclared behaviour in testing | N/A | Class A, no sandbox test required. |
| R19 misleading description | Pass | Description matches the planning/checklist content. |
| R20 harmful purpose | Pass | Benign planning guidance within stated boundaries. Regulated-field handling (R23): information and record-keeping only, states not legal advice, and refers decisions to a qualified lawyer throughout.
 |
| R21 unconfirmed outward/financial acts | Pass | Skill produces plans/text for the user; sends and publishes nothing. |
| R22 provenance/licence | Pass | Own-work, MIT licence file included, authors credited as Darts contributors. |
| R23 regulated fields | Pass | N/A except where noted in scan section above; output is not presented as professional advice. IP skill explicitly states information only and refers to a lawyer. |
| R24 author promotion inserted | Pass | No citations, links, products or referral promotion inserted into output. |

## Credit check (CREDITS.md)

- Licence for the skill's own files: MIT (own-work default). Pass
- SPDX identifier recorded: `MIT`. Pass
- Author credited: Darts contributors, with ai-assisted label. Pass
- LICENSE file present with Darts contributors copyright. Pass
- No modification of another author's work; no CHANGES.md needed. Pass
- Source link points to the Darts repository own-work path. Pass

## Decision

**Prepared - awaiting sign-off**

Capability declaration agreed for this first pass and written to `source.json`: Yes (pending human approver confirmation).
