# Review checklist: `stock-snapshot`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (skills/stock-snapshot)
- **Content SHA-256:** `90cb3cf678de5ff630adc29ac695f53af70d77353b8c8b31a04aa414dd6bda27`
- **Risk class:** C - Class C: the instructions tell the agent to run a curl command against query1.finance.yahoo.com (an external service), so the highest applicable class is C even though there is no bundled code.
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `SKILL.md` | 67 | yes |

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
| URLs and domains | Pass | `mohitagw15856.github.io` - author's browser promo link at the end of SKILL.md; a human-facing link, never contacted by the skill; `query1.finance.yahoo.com` - the stock quote endpoint the agent is told to query; declared as the network capability |
| Shell patterns | Pass | see Findings disposition |

## Findings disposition

- None flagged by the scanner. Manual review: the endpoint is unofficial and may be delayed - the skill itself says so and forbids inventing a price. The R23 gap (no mention of a qualified professional) was fixed, see Modifications.

## Safety checklist (SAFETY.md §8)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | pinned commit, author credited, MIT allows redistribution |
| B. Instructions | Pass | description matches behaviour; no override/hide/skip-safety, fetch-and-obey or reviewer-addressed text; no hidden content |
| C. Code | N/A | no bundled code |
| D. Dependencies | N/A | none |
| E. Network | Pass | `query1.finance.yahoo.com` - the Yahoo Finance public chart endpoint the agent is told to query with curl; needed for the stated purpose (a stock quote snapshot). HTTPS in the command. No other domain is contacted. No credential is used. |
| F. Credentials and personal data | Pass | no credential access; no personal data collection |
| G. System integrity | Pass | no persistent changes, privilege elevation or agent-config changes |
| H. Behaviour | Pending | sandbox test not yet run (sign-off prep); no code is bundled, but the curl call needs a monitored sandbox run before approval |


## Capability declaration

`executes_code` false; filesystem read `working-folder`, write `none`; `network` ["query1.finance.yahoo.com"]; `credentials` []; `installs_packages` []; `persistent_changes` false; `destructive_actions` [].

## Primary role

`finance/investment-research` - checked against `taxonomy/taxonomy.json` and fits the content.

## Modifications

Yes - see `CHANGES.md`.

- Added one sentence to the advice fence: for a real investment decision, say that a licensed financial adviser should be consulted (SAFETY.md R23). `content_sha256` was recomputed over the final hosted folder (LICENSE, SKILL.md, CHANGES.md).
- A top-of-file notice was added to `SKILL.md`.
- The source hash is of the final hosted folder; the scan copy in this folder is the pre-change scan.

## Verdict

**Prepared** - awaiting named human sign-off.

**Sandbox: pending (sign-off prep). Second review: pending.**
