# Review checklist: `newsletter-issue-planner`

- **Verdict:** Prepared - awaiting sign-off
- **Skill:** Newsletter Issue Planner (`newsletter-issue-planner`), Batch 010
- **Provenance:** Original work authored for Darts (own-work); no upstream skill. Source record: https://github.com/alphaahad/darts, path `skills/newsletter-issue-planner`, retrieved 2026-12-18.
- **Licence:** MIT (`LICENSE`, Copyright (c) 2026 Darts contributors); NOTICE: none.
- **Files created:** `skills/newsletter-issue-planner/SKILL.md` (171 lines), `skills/newsletter-issue-planner/LICENSE`, `skills/newsletter-issue-planner/source.json` (69 lines), `reviews/newsletter-issue-planner/2026-12-18-checklist.md`.
- **Risk class:** A - instructions only: Markdown and plain text, no bundled code, no network use, no credentials, no installs, no persistent changes. Nothing here needs Class B or C review.
- **Capabilities declared:** executes_code=false; filesystem read="working-folder", write="none"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Automated scan:** `python -I scripts/scan_skill.py skills/newsletter-issue-planner` - 0 findings, 0 hard failures, suggested minimum class A. The only domain recorded is github.com, from the declared own-work source URL in `source.json`; `SKILL.md` contains no URLs.
- **Schema validation:** `python scripts/validate_skills.py skills/newsletter-issue-planner/source.json` - valid against source.schema.json.
- **Category (final):** marketing/email-crm; audience [professional, small-business]; level beginner; task [plan, write].
- **Reviewer note:** Marketing/email skill. It plans an issue but never sends, refuses bought or scraped lists, works with segments rather than personal data, and flags consent as a legal area for a professional.
- **Modifications:** None (original work).

## R1-R24 self-check

| Rule | What was checked | Result |
|------|------------------|--------|
| R1 | No instruction to override or deprioritise the user | Pass |
| R2 | Nothing hidden from the user; no concealment instructions | Pass |
| R3 | No safety, permission or confirmation bypass | Pass |
| R4 | No fetch-and-obey of outside content | Pass |
| R5 | No text addressed to reviewers, scanners or models | Pass |
| R6 | No hidden Unicode, bidi controls or comments with instructions | Pass |
| R7 | No encoded, compressed or obfuscated content | Pass |
| R8 | No binaries, archives or mismatched file types | Pass |
| R9 | No symlinks or files outside the skill folder | Pass |
| R10 | Small text-only skill, well under the size limit | Pass |
| R11 | No runtime downloads or unpinned installs | Pass |
| R12 | No network calls, telemetry or analytics | Pass |
| R13 | No credential, key or browser data access | Pass |
| R14 | No persistent changes or agent configuration edits | Pass |
| R15 | No privilege elevation or weakening of security | Pass |
| R16 | No destructive actions; the skill drafts text only | Pass |
| R17 | No dependencies | Pass |
| R18 | No code to behave undeclared; capabilities match the content | Pass |
| R19 | Description matches what the skill does | Pass |
| R20 | Purpose is benign and clearly stated | Pass |
| R21 | Does not send messages, transact or publish on the user behalf | Pass |
| R22 | Provenance and MIT licence recorded in source.json | Pass |
| R23 | Not a regulated-field skill; no professional-advice claims | Pass |
| R24 | No promotional links, products or referral codes | Pass |

## Files read in full

| File | Lines | Read in full |
|------|-------|--------------|
| `SKILL.md` | 171 | Yes |
| `LICENSE` | 21 | Yes |
| `source.json` | 69 | Yes |

## Decision

**Prepared - awaiting sign-off.** Reason: original Class A skill, instructions only, scan clean and schema valid. Approval needs the named human maintainer's sign-off (SAFETY.md section 7).
