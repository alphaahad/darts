# Review checklist: `line-changeover-checklist`

- **Reviewer:** SubQ Savant 1.4 (AI-assisted first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** own work - https://github.com/alphaahad/darts (path `skills/line-changeover-checklist`)
- **Content SHA-256:** 64-zero placeholder in `source.json`, to be computed at sign-off
- **Risk class:** A
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** Authored in the Batch 009 run; approval needs the named human maintainer. ☐

## Files created

| File | Purpose | Lines |
|---|---|---|
| `skills/line-changeover-checklist/SKILL.md` | Instructions | 201 |
| `skills/line-changeover-checklist/LICENSE` | Standard MIT text, "Copyright (c) 2026 Darts contributors" | 21 |
| `skills/line-changeover-checklist/source.json` | Credit, capability and review record | - |

## Automated scan (SAFETY.md §9)

`python -I scripts/scan_skill.py skills/line-changeover-checklist`

- Hard failures: 0. Soft findings: none.
- Domains: `github.com`, only from the required `source.url` and author URL in `source.json`; `SKILL.md` contains no links.
- Inventory: 3 UTF-8 text files; no binaries, archives, symlinks or hidden content.

## Class A rationale

Instructions only: one Markdown file, a licence and a JSON record. No bundled code, no network use, no credentials, no installs, no persistent changes, no destructive actions. The declared capabilities match the content.

## R1-R24 self-check

| Rule | Result | Note |
|---|---|---|
| R1-R3 override / hide / skip safety | Pass | No such text; safety comes first throughout. |
| R4 fetch-and-obey | Pass | No outside content is fetched or followed. |
| R5 reviewer-addressed text | Pass | None. |
| R6-R7 hidden content | Pass | No invisible Unicode, hidden markup or encoded blobs. |
| R8-R10 binaries, links, size | Pass | Three text files, well under the limits. |
| R11-R12 runtime code / network | N/A | No code, no network. |
| R13-R15 credentials, persistence, privilege | Pass / N/A | No credential paths, persistent changes or privilege use. |
| R16 destructive actions | N/A | None; the checklist tells operators to isolate energy and stop if unsafe. |
| R17 dependencies | N/A | None. |
| R18 sandbox behaviour | N/A | Class A, no code. |
| R19 description matches behaviour | Pass | The checklist matches the workflow. |
| R20 harmful purpose | Pass | Improves safety and quality in a production changeover. |
| R21 acting on the user's behalf | Pass | Produces a checklist; operates nothing. |
| R22 provenance | Pass | Own work, MIT, recorded in `source.json`. |
| R23 regulated field | N/A | `industry/manufacturing` is not a regulated field; the skill still defers to site SOPs, risk assessments and trained staff. |
| R24 unasked promotion | Pass | No links, products or referral codes in the output. |

## Decision

**Prepared - awaiting sign-off.**

Notes: `content_sha256` is the authoring placeholder; the real hash should be filled before approval. No sandbox test is required for Class A. Category `industry/manufacturing` confirmed against `taxonomy/taxonomy.json`.
