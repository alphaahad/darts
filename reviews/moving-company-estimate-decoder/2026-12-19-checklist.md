# Review checklist: `moving-company-estimate-decoder`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (skills/moving-company-estimate-decoder)
- **Content SHA-256:** `9559ba3366cc1290835ccca1b5ce0e707ec162614efb389bdbb90dde4ce973f8`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `references/worked-example.md` | 44 | yes |
| `SKILL.md` | 82 | yes |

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

- Not a regulated market role (everyday), and the skill still carries a 'not legal/financial advice' line pointing to a qualified professional.

## Capability declaration

`executes_code` false; filesystem read `working-folder`, write `none`; `network` []; `credentials` []; `installs_packages` []; `persistent_changes` false; `destructive_actions` [].

## Primary role

`everyday/shopping` (also `everyday/home`) - verified against `taxonomy/taxonomy.json` and fits the content.

## Modifications

Removed the author's browser promo line. See `CHANGES.md`.

## Verdict

**Prepared** - awaiting named human sign-off.
