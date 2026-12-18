# Review checklist: `influencer-marketing`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (skills/influencer-marketing)
- **Content SHA-256:** `a30b455da9553455e71f0d9eec5db55c9c86450f23abaf4f61c4a7c1d572625b`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 209 | yes |
| `evals/evals.json` | 103 | yes |
| `references/newsletter-sponsorships.md` | 76 | yes |
| `references/paid-ads-creator-program.md` | 79 | yes |
| `references/telegram-channels.md` | 111 | yes |
| `references/ugc-creator-program.md` | 91 | yes |

## Automated scan

| Check | Result | Note |
|---|---|---|
| File inventory | Pass | 7 text files; no binaries, archives or symlinks |
| Hidden Unicode | Pass | none |
| Encoded / high-entropy content | Pass | none |
| Injection patterns | Pass | no R1-R5 hits |
| Hidden markup | Pass | none |
| Secrets | Pass | none seen in the full read |
| Static analysis | N/A - no code files. |
| Dependency vulnerabilities | N/A - no dependencies. |
| URLs and domains | Pass | `github.com` - tool-registry and integration links in the text; `tgscope.io` - cited Telegram analytics source in a reference its team contributed (disclosed in the file). Human-facing links only; the skill never contacts them. |
| Shell patterns | Pass - none. |

## Findings disposition

- None from the scanner (0 hard failures, 0 soft findings).
- references/telegram-channels.md discloses that it was contributed by the TGScope team and cites their studies; the disclosure is explicit and benchmarks are labelled as one vendor's dataset. Acceptable, noted for the human reviewer.

## Safety checklist (SAFETY.md §8)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | pinned commit `90606af73c0848bc7d86e011a2e305c83961e0b3`, author credited, MIT allows redistribution |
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

`marketing/social` - checked against `taxonomy/taxonomy.json` and fits the content.

## Modifications

None - copied verbatim; the content hash matches the automated scan.

## Verdict

**Prepared** - awaiting named human sign-off.
