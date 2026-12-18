# Review checklist: `referrals`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (skills/referrals)
- **Content SHA-256:** `7aaa2dc051060d8b97179a2059a1813eacd64729b87a6be3d24e02ce8a4307ab`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 283 | yes |
| `evals/evals.json` | 202 | yes |
| `references/affiliate-operations.md` | 64 | yes |
| `references/affiliate-programs.md` | 186 | yes |
| `references/program-examples.md` | 158 | yes |
| `references/review-platform-rules.md` | 36 | yes |
| `references/review-program-operations.md` | 62 | yes |
| `references/review-programs.md` | 96 | yes |
| `references/viral-mechanisms.md` | 102 | yes |

## Automated scan

| Check | Result | Note |
|---|---|---|
| File inventory | Pass | 10 text files; no binaries, archives or symlinks |
| Hidden Unicode | Pass | none |
| Encoded / high-entropy content | Pass | none |
| Injection patterns | Pass | no R1-R5 hits |
| Hidden markup | Pass | none |
| Secrets | Pass | none seen in the full read |
| Static analysis | N/A - no bundled code files. |
| Dependency vulnerabilities | N/A - no dependencies. |
| URLs and domains | Pass | `github.com`, `documentation.g2.com`, `help.rewardful.com`, `legal.g2.com`, `legal.trustpilot.com`, `stripe.com`, `support.google.com`, `support.partnerstack.com`, `www.capterra.com`, `www.ftc.gov`, `www.rewardful.com` - documentation and marketing links cited in reference text. The one shell snippet (a redirect trace in references/affiliate-programs.md) runs only on a URL the user supplies when they ask to verify a partner link; no fixed endpoint and no automatic network use. |
| Shell patterns | Pass - one documented `curl` diagnostic (no pipe to shell, no `rm -rf`, no `sudo`); only at the user's request on their own URL. |

## Findings disposition

- None from the scanner (0 hard failures, 0 soft findings).
- The optional `curl` redirect trace in references/affiliate-programs.md is a user-requested diagnostic against a user-supplied partner URL. It is not run automatically, and it handles no credentials (cookie values are told to be kept out of notes). Dispositioned as acceptable; no fixed network endpoint is involved.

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

`marketing/growth` - checked against `taxonomy/taxonomy.json` and fits the content.

## Modifications

None - copied verbatim; the content hash matches the automated scan.

## Verdict

**Prepared** - awaiting named human sign-off.
