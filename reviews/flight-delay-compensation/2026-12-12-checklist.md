# Review record: flight-delay-compensation

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: all files; upstream diff = notice, not-advice line, US-position step 0, promo link removed; all declared. Drafts only; the user sends. Not in a regulated market, but already carries a not-legal-advice line.
Blockers: none
Proposed changes:
1. `SKILL.md` Required Inputs, replace "- **Where you are based / flying from** — this drives which regime applies" with "- **Where you flew from and to, and the airline** — these drive which regime applies (your nationality or where you live usually does not)". Reason: EU261/UK261 turn on departure airport and carrier, not the passenger's residence; the current wording can push the agent to the wrong regime.
2. `SKILL.md` step 0, after "US federal rules give no cash compensation for delays or cancellations" add "(at the time of writing; US DOT rules have been proposed and withdrawn before, so check transportation.gov for the current position)". Reason: a flat statement on a moving rule; keeps the US claim honest over time. Record both in CHANGES.md.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
