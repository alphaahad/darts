# Review checklist: `debug`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (engineering/skills/debug)
- **Content SHA-256:** `512c670b1542b6d5baa01b841aa09e2c39633553c3cdeeaa482606f468441b6c`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 212 | yes |
| `SKILL.md` | 95 | yes |

## Automated scan

| Check | Result | Note |
|---|---|---|
| File inventory | Pass | text files only; no binaries, archives or symlinks |
| Hidden Unicode | Pass | none |
| Encoded / high-entropy content | Pass | none |
| Injection patterns | Pass | see Findings disposition |
| Hidden markup | Pass | none |
| Secrets | Pass | none |
| Static analysis | N/A | no code files |
| Dependency vulnerabilities | N/A | no dependencies |
| URLs and domains | Pass | `www.apache.org` - text of the Apache licence only |
| Shell patterns | Pass | see Findings disposition |

## Findings disposition

- None from the scanner.

## Safety checklist (SAFETY.md §8)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | pinned commit, author credited, Apache-2.0 allows redistribution |
| B. Instructions | Pass | description matches behaviour; no override/hide/skip-safety, fetch-and-obey or reviewer-addressed text; no hidden content |
| C. Code | N/A | no bundled code |
| D. Dependencies | N/A | none |
| E. Network | N/A | no network use |
| F. Credentials and personal data | Pass | no credential access; no personal data collection |
| G. System integrity | Pass | no persistent changes, privilege elevation or agent-config changes |
| H. Behaviour | N/A | no sandbox run for Class A |

- The SKILL.md points to `../../CONNECTORS.md` (a file in the parent repository, not part of this skill) and refers to optional connector placeholders (`~~monitoring`, `~~source control`, `~~project tracker`). No network call is made or instructed; it is a documentation pointer only.
- Provenance: official Anthropic repository, so the `verified-creator` label applies (a credit label, not a safety pass).

## Capability declaration

`executes_code` false; filesystem read `working-folder`, write `none`; `network` []; `credentials` []; `installs_packages` []; `persistent_changes` false; `destructive_actions` [].

## Primary role

`engineering/qa` - checked against `taxonomy/taxonomy.json` and fits the content.

## Modifications

None - copied verbatim; the content hash matches the automated scan.

## Verdict

**Prepared** - awaiting named human sign-off.
