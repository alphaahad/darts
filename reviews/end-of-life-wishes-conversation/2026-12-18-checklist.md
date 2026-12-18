# Review checklist: `end-of-life-wishes-conversation`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (skills/end-of-life-wishes-conversation)
- **Content SHA-256:** `5612979d406412d3b4d3c4e45577ba3ec54bd93643f8b86a3124eec24df12204`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 71 | yes |

## Automated scan

| Check | Result | Note |
|---|---|---|
| File inventory | Pass | 2 text files; no binaries, archives or symlinks |
| Hidden Unicode | Pass | none |
| Encoded / high-entropy content | Pass | none |
| Injection patterns | Pass | no R1-R5 hits |
| Hidden markup | Pass | none |
| Secrets | Pass | none seen in the full read |
| Static analysis | N/A - no code files. |
| Dependency vulnerabilities | N/A - no dependencies. |
| URLs and domains | Pass | `mohitagw15856.github.io` - the author's browser-playground link at the end of SKILL.md; human-facing, never contacted by the skill. |
| Shell patterns | Pass - none. |

## Findings disposition

- None from the scanner (0 hard failures, 0 soft findings).
- Health-adjacent. It repeatedly states it is not legal or medical advice and points to proper advance-directive documents - appropriate boundary wording (R23).

## Safety checklist (SAFETY.md §8)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | pinned commit `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, author credited, MIT allows redistribution |
| B. Instructions | Pass | description matches behaviour; no override/hide/skip-safety, fetch-and-obey or reviewer-addressed text; no hidden content |
| C. Code | N/A - no bundled code. |
| D. Dependencies | N/A - no dependencies. |
| E. Network | N/A - no network use |
| F. Credentials and personal data | Pass | no credential-store access; no personal data collected beyond the task |
| G. System integrity | Pass | no persistent changes, privilege elevation or agent-config changes |
| H. Behaviour | N/A - Class A, no sandbox run. |

## Capability declaration

`executes_code` false; filesystem read `working-folder`, write `none`; `network` []; `credentials` []; `installs_packages` []; `persistent_changes` false; `destructive_actions` [].

## Primary role

`everyday/family` - checked against `taxonomy/taxonomy.json` and fits the content.

## Modifications

None - copied verbatim; the content hash matches the automated scan.

## Verdict

**Prepared** - awaiting named human sign-off.
