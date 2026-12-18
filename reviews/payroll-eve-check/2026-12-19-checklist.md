# Review checklist: `payroll-eve-check`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (skills/payroll-eve-check)
- **Content SHA-256:** `a0d882106bc2b0edab8e71d53026188ea83d34788362c1a001f7e8e9b84969fb`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 75 | yes |

All files were read in full. No binaries, archives, symlinks or hidden files.

## Automated scan

| Check | Result | Note |
|---|---|---|
| File inventory | Pass | text files only; no binaries, archives or symlinks |
| Hidden Unicode | Pass | none |
| Encoded / high-entropy content | Pass | none |
| Injection patterns | Pass - none | |
| Hidden markup | Pass | none |
| Secrets | Pass | none |
| Static analysis | N/A | no code files |
| Dependency vulnerabilities | N/A | no dependencies |
| URLs and domains | Pass | `mohitagw15856.github.io` - the author's browser promo link at the end of SKILL.md; a human-facing link, never contacted by the skill (removed in preparation) |
| Shell patterns | Pass | none |

## Findings disposition

- None from the scanner.

## Safety checklist (SAFETY.md §8)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | pinned commit, author credited, MIT allows redistribution |
| B. Instructions | Pass | description matches behaviour; no override/hide/skip-safety, fetch-and-obey or reviewer-addressed text; no hidden content |
| C. Code | N/A | no bundled code |
| D. Dependencies | N/A | none |
| E. Network | N/A | no network use |
| F. Credentials and personal data | Pass | no credential access; no personal data collection |
| G. System integrity | Pass | no persistent changes, privilege elevation or agent-config changes |
| H. Behaviour | N/A | no sandbox run for Class A |

- Regulated finance market. The original had no disclaimer at all, so a short not-advice line pointing to a payroll provider or accountant was added (R23).

## Capability declaration

`executes_code` false; filesystem read `working-folder`, write `none`; `network` []; `credentials` []; `installs_packages` []; `persistent_changes` false; `destructive_actions` [].

## Primary role

`finance/accounting` (also `business/operations`) - verified against `taxonomy/taxonomy.json` and fits the content.

## Modifications

Removed the author's browser promo line and a dangling `docs/duet` reference, and added an R23 not-advice line. See `CHANGES.md`.

## Verdict

**Prepared** - awaiting named human sign-off.
