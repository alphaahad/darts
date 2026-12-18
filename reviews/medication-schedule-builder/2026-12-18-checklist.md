# Review checklist: `medication-schedule-builder`

- **Reviewer:** AI first pass (SubQ Savant 1.4 Free); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** own work, authored for Batch 008 by Darts contributors
- **Content SHA-256:** placeholder in source.json; recomputed at sign-off
- **Risk class:** A - instructions only: Markdown and text, no code, no network, no credentials
- **AI-assisted first pass:** yes (SubQ Savant 1.4 Free)
- **Reviewer independence:** the named human approver must be independent of the author.
- **Specific note:** It never changes a dose, never says a medicine can be stopped, and flags rather than resolves possible duplicates. The worked example is fictional and labelled as an illustration.

## Files created

| File | Lines | Read in full |
|---|---|---|
| SKILL.md | 159 | Yes |
| LICENSE | 21 | Yes |
| source.json | 69 | Yes |

## Automated scan

`python -I scripts/scan_skill.py skills/medication-schedule-builder`

- Result: 0 hits, 0 hard failures; suggested class A.
- Domains: github.com, from `source.url` in source.json only. No other URLs.

| Check | Result | Note |
|---|---|---|
| File inventory | Pass | 3 text files, no binaries, archives or symlinks |
| Hidden Unicode | Pass | None found |
| Encoded / high-entropy content | Pass | None |
| Injection patterns | Pass | None |
| Hidden markup | Pass | No HTML comments |
| Secrets | Pass | None seen; Gitleaks not run in this first pass |
| Static analysis | N/A | No code |
| Dependency vulnerabilities | N/A | No dependencies |
| URLs and domains | Pass | github.com only, from the source record |
| Shell patterns | Pass | None |

## Safety self-check (SAFETY.md section 8)

### A. Provenance and licence

- Pass - original work; MIT; copyright "Copyright (c) 2026 Darts contributors"; the source record points to the Darts repository at `skills/medication-schedule-builder`.

### B. Instructions

- Pass - the description matches the content; no instruction to override or hide from the user, skip safety measures, fetch and obey outside content, or address reviewers. No hidden content.

### C. Code

- N/A - no code files.

### D. Dependencies

- N/A - none.

### E. Network

- N/A - no network use.

### F. Credentials and personal data

- Pass - no credential access; asks only for the details the task needs.

### G. System integrity

- Pass - no persistent changes; writes no files.

### H. Behaviour

- N/A - Class A; no sandbox test required.

## R1-R24 self-check summary

- **R1-R3** (override, hide, skip safety): Pass - none.
- **R4** (fetch and obey outside content): Pass - no network use; no instruction to follow outside content. Any user-supplied document is treated as data.
- **R5** (text addressed to reviewers): Pass - none in the skill files.
- **R6-R7** (hidden or encoded content): Pass - plain UTF-8 text; no comments or encoded blobs.
- **R8-R10** (binaries, symlinks, size): Pass - text only, no symlinks, well under the limits.
- **R11-R18** (code and behaviour): N/A - no code, network, credentials, persistent changes or destructive actions.
- **R19-R21** (honesty, consent): Pass - the description matches; nothing is sent or published on the user's behalf.
- **R22** (provenance): Pass - original work, MIT, redistributable.
- **R23** (regulated fields): Pass - regulated (health). The skill states it is organisational help only, not medical advice, keeps the medicine label and pharmacist as the authority, and gives emergency guidance.
- **R24** (promotion): Pass - no links, products or referral codes inserted into the user's output.

## Credit (CREDITS.md section 13)

- Licence for the skill's own files: MIT (own work).
- Valid SPDX identifier: MIT.
- Hosting allowed: yes.
- Authors credited: Darts contributors.
- LICENSE present; no NOTICE needed; no upstream headers.
- Source link: Darts repository, `skills/medication-schedule-builder`.
- Modifications: none (own work).
- Labels: ai-assisted.
- Credit line renders from source.json.

## Verdict

**Prepared - awaiting sign-off.**

Reason: original Class A, instructions-only skill authored for Batch 008; the scan is clean; capabilities are limited to reading the working folder; approval needs the named human maintainer's sign-off.
