# Review checklist: `error-recovery`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/aden-hive/hive @ `7a96ac2b50f2d2c4a59c5ebed3ccb93ac88d6868` (path `core/framework/skills/_default_skills/error-recovery`)
- **Content SHA-256:** `b691bf5d93ea4fa50ca1b9852b02f0357e65219c0516802569735a9493948ec4` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE` copied verbatim; no NOTICE upstream)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 190 | yes |
| `SKILL.md` | 30 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `www.apache.org` (appears only inside the Apache-2.0 licence text).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write ["working-folder", "the task database named by $DB_PATH"] - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`engineering/devops`

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

An agent-internal recovery protocol: classify the failure, retry once, fix or skip, escalate when blocked. It may update the colony task database through sqlite3 with `$DB_PATH` - declared as a write target. It explicitly never silently drops a failed item. Apache-2.0 with the copyright line in the appendix ('Copyright 2024 Aden').
