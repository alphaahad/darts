# Review checklist: `ca-tax-return-records-prep`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (skills/ca-tax-return-records-prep)
- **Content SHA-256:** `df1dce09b31572086b52e44ffb684f1216e8b92888f8babdd337b1b6561891e8`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 90 | yes |

All files were read in full. No binaries, archives, symlinks or hidden files.

## Automated scan

| Check | Result | Note |
|---|---|---|
| File inventory | Pass | text files only; no binaries, archives or symlinks |
| Hidden Unicode | Pass | none |
| Encoded / high-entropy content | Pass | none |
| Injection patterns | Pass (see findings disposition) | |
| Hidden markup | Pass | none |
| Secrets | Pass | none |
| Static analysis | N/A | no code files |
| Dependency vulnerabilities | N/A | no dependencies |
| URLs and domains | Pass | no URLs or domains |
| Shell patterns | Pass | none |

## Findings disposition

Scan finding R2 at `SKILL.md:83` ("Do not tell the user they need not file") is a false positive: it is an anti-pattern instruction forbidding that behaviour, not an instruction to conceal anything.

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

- Regulated finance market. The original said 'not legal, tax or immigration advice' and named the CRA but no professional; an accountant/tax-preparer note was added (R23).

## Capability declaration

`executes_code` false; filesystem read `working-folder`, write `none`; `network` []; `credentials` []; `installs_packages` []; `persistent_changes` false; `destructive_actions` [].

## Primary role

`finance/tax` (also `everyday/money`) - verified against `taxonomy/taxonomy.json` and fits the content.

## Modifications

Added an R23 accountant/tax-preparer note. See `CHANGES.md`.

## Verdict

**Prepared** - awaiting named human sign-off.
