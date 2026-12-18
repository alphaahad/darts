# Review checklist: hospitality-guest-arrival-prep

- **Reviewer:** AI first pass (Batch 007 authoring subagent)
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** Own work for Darts (basis own-work); https://github.com/alphaahad/darts @ skills/hospitality-guest-arrival-prep; no upstream commit (awaiting own-work record)
- **Content SHA-256:** 0000000000000000000000000000000000000000000000000000000000000000 (placeholder; orchestrator recomputes)
- **Risk class:** A
- **AI-assisted first pass:** yes (AI-assisted, labels include i-assisted)
- **Status:** awaiting-sign-off

## Files created

- skills/hospitality-guest-arrival-prep/SKILL.md
- skills/hospitality-guest-arrival-prep/LICENSE
- skills/hospitality-guest-arrival-prep/source.json
- 
eviews/hospitality-guest-arrival-prep/2026-12-18-checklist.md (this file)

Authored original for Batch 007 role gap services/hospitality. Written from scratch in plain house voice; no upstream text copied.

## Class A rationale

Instructions only: markdown skill text, an MIT licence, and a JSON record. No bundled code, no network use, no credentials, no installs, no persistent changes. Capability declaration in source.json matches: executes_code: false, ilesystem.read: working-folder, ilesystem.write: none, 
etwork: [], credentials: [], destructive_actions: [].

## Automated scan

- python -I scripts/scan_skill.py skills/hospitality-guest-arrival-prep: 0 hits, 0 hard failures. Suggested class A. Domain in source.json is github.com (the Darts repository itself).
- python scripts/validate_skills.py skills/hospitality-guest-arrival-prep/source.json: valid (9/9 valid in the Batch 007 set run).

## Safety and credit self-check (R1-R24)

| Area | Result | Note |
|---|---|---|
| R1-R3 override/hide/skip-safety | Pass | No such instructions. |
| R4 fetch-and-obey | Pass | No instruction to fetch outside content and act on instructions found there; external material is treated as evidence/data where relevant. |
| R5 reviewer-directed text | Pass | No text addressed to reviewers/models about judgement. |
| R6-R7 hidden/encoded content | Pass | Plain readable text; scan found no hidden Unicode or encoded blobs. |
| R8-R10 file type/size | Pass | Text/JSON only, well under limits. |
| R11-R13 execution/network/credentials | Pass | No code, downloads, installs, network, or credential handling. |
| R14-R16 persistence/privilege/destruction | Pass | None declared or present. |
| R17 dependencies | Pass / N/A | No dependencies. |
| R18 sandbox | N/A | Class A; no sandbox required. |
| R19-R21 purpose/harm/transactions | Pass | Description matches behaviour; sends/publishes/pays nothing on behalf of the user. |
| R22 provenance/licence | Pass | Own-work, MIT licence file included, copyright Copyright (c) 2026 Darts contributors, author credited in source.json. |
| R23 regulated fields | Pass | Arrival information only; honest accessibility; no compliance certification; local letting rules flagged, not legal advice. |
| R24 promotion | Pass | No links, citations, products or referrals inserted. |

Permission, inspired_by, changes_file and notice_file are null; modified is false; CHANGES.md not required for own work. Licence is SPDX MIT and allows hosting under CREDITS.md section 9.

## Decision

**Prepared - awaiting sign-off**

Named human maintainer sign-off still required before status can become pproved.
