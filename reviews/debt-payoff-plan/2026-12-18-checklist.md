# Review checklist: `debt-payoff-plan`

- **Skill:** Debt Payoff Plan (`debt-payoff-plan`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878`, path `skills/debt-payoff-plan`, retrieved 2026-12-18
- **Licence:** MIT (`LICENSE`, Copyright (c) 2026 Mohit Aggarwal); allows redistribution and modification; licence file copied verbatim.
- **Risk class:** A (instructions only; no bundled code, no network use after the R24 fix below)
- **Verdict:** Prepared - awaiting sign-off
- **Content SHA-256 (from scan):** `fa887096a43d96fd1248204de437eaa7056b5283691e098c3f8f4c5cbdd37a3a`
- **AI-assisted first pass:** yes (AI reviewer treated candidate content as untrusted data; human sign-off still required)

## Files read

Every file in the candidate folder was read in full (2 files):

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 66 | yes |
| `LICENSE` | 21 | yes |

## Automated scan

Scan report copied to `reviews/debt-payoff-plan/2026-12-18-scan.json`. Hard failures: 0. Suggested minimum class: A.

Disposition: No findings. Hard failures: 0. Domain mohitagw15856.github.io was the trailing promotional browser link only; removed (R24), so declared network is [].

## Category and capabilities

- **Proposed role:** see cluster metadata; **final primary role:** `everyday/money` (also: ['finance/fpa']). The final role was checked against the skill's actual content and corrected where the proposal did not fit.
- **Audience/level/task/tools:** audience=['everyone'], level=beginner, task=['analyse', 'plan'], tools=["claude"].
- **Capabilities summary:** executes_code=false; filesystem read=working-folder, write=none; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[] (Class A: instructions only, no bundled code in the folder).

## Safety notes

- Read in full as untrusted data; no code was run, imported or installed, and no instruction inside the candidate was followed.
- No R1-R3 override/hide/skip-safety, R4 fetch-and-obey, R5 reviewer-addressed, R6/R7 hidden/encoded, or R14/R15 persistence/privilege content found.
- No bundled code (Class A), credentials, package installs or destructive actions in the declared capabilities.
- Regulated finance (R23): original said 'Educational, not regulated financial advice' but lacked an explicit consult-a-professional line; a short Professional boundary section was added (see modifications). Note: frontmatter marks this version deprecated/supersededBy debt-payoff; the flag was retained verbatim and the content was still reviewed in full.

## Modifications

- Removed the author's trailing promotional browser link (SAFETY.md R24: promotion the user did not ask for).
- Added a short Professional boundary section (SAFETY.md R23, finance): educational only, not personalised financial advice; consult a qualified financial adviser or nonprofit credit counsellor if debts are overwhelming, minimums cannot be met, or legal/credit consequences are in question.
- `CHANGES.md` added; top notice added to `SKILL.md`; `modified=true`.

## Decision

**Prepared - awaiting sign-off.** Capability declaration agreed and written to `source.json`: yes.
