# Review checklist: `playwright-cli-pointer`

- **Reviewer:** AI first pass (SubQ Savant 1.4); named human sign-off pending
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (skills/playwright-cli-pointer)
- **Content SHA-256:** `1ead2f58c50daf6e60493b50c618a745aacb297f7acf8e69e39555583df9db6c`
- **Risk class:** A
- **AI-assisted first pass:** yes (tool: SubQ Savant 1.4)
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `CHANGES.md` | 11 | yes |
| `LICENSE` | 21 | yes |
| `SKILL.md` | 119 | yes |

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
| URLs and domains | Pass | `github.com` - credit/documentation link, not contacted; `mohitagw15856.github.io` - author's browser promo link at the end of SKILL.md; a human-facing link, never contacted by the skill |
| Shell patterns | Pass | see Findings disposition |

## Findings disposition

- R11 (shell pattern) x2 at the `npm install -g @playwright/cli@latest` and `npx skills add` lines: unpinned installs. Disposition: genuine; resolved by replacing them with instructions to install from the upstream repositories at a pinned release tag or commit.

## Safety checklist (SAFETY.md Â§8)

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


## Capability declaration

`executes_code` false; filesystem read `working-folder`, write `none`; `network` []; `credentials` []; `installs_packages` []; `persistent_changes` false; `destructive_actions` [].

## Primary role

`engineering/qa` - checked against `taxonomy/taxonomy.json` and fits the content.

## Modifications

Yes - see `CHANGES.md`.

- Replaced the unpinned `npm install -g @playwright/cli@latest` and `npx skills add vercel-labs/agent-skills` commands with pinned install instructions; adjusted the matching quality check. `content_sha256` was recomputed over the final hosted folder (LICENSE, SKILL.md, CHANGES.md).
- A top-of-file notice was added to `SKILL.md`.
- The source hash is of the final hosted folder; the scan copy in this folder is the pre-change scan.

## Verdict

**Prepared** - awaiting named human sign-off.
