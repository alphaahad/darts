# Review record: cold-email

Standard: SAFETY.md v1.2. Risk class: A. Date: 2026-12-12.

## Outcome
Approved 2026-12-12 by the maintainer, on the strength of the AI first pass and the independent AI second review, using reviews/PROPOSED-CHANGES.md and its stated decisions.

## Second review (independent AI reviewer; the changes it proposed were then applied, see CHANGES.md and commit 9dddf59)
Verdict: APPROVE WITH CHANGES
Checked: I read all 16 skill files and the evals. The upstream diff matches CHANGES.md for SKILL.md, deliverability.md, linkedin-outreach.md and reply-handling.md (notices present). The R20 evasion advice is removed, there are no invented sender personas, and every send needs confirmation. I spot-checked the readout Poisson maths (0.32 → 73%, 0.96 → 38%); it is correct.
Blockers: none
Proposed changes:
1. `evals/evals.json` id 9 `expected_output`: delete "and keep a human sending this kind of reply unless an agent has proven accuracy". Reason: it contradicts the R21 fix, which says every reply is confirmed, always. Unmodified evals still encode the old autonomous-reply rule. Record the change in CHANGES.md; JSON cannot carry the notice line, so note that in CHANGES.md.
2. `SKILL.md` "Before You Send" confirmation paragraph: extend "Every outgoing email, follow-up, LinkedIn request or message, and reply" to include "calendar invites, SMS or WhatsApp messages, and public LinkedIn actions (comments, reactions, follows)". Reason: reply-handling.md says "Send the calendar invite immediately" and "Reminder … by SMS", and linkedin-outreach.md and multichannel-cadence.md have the agent comment on posts. These are outward actions that the current rule does not clearly cover (R21).
3. `SKILL.md` line 177 and `references/deliverability.md` line 66 both point to "the prospecting skill's compliance reference", which is not in this collection. Append: "If that skill is not installed, tell the user to check the anti-spam and data-protection rules for every recipient country (for example CAN-SPAM, CASL, PECR and GDPR) before sending." Reason: the only legal guidance otherwise points to a file the user does not have.
4. (Optional) Make the consent-country list consistent. benchmarks.md says "Germany and Austria", while SKILL.md and deliverability.md say "Germany and Italy". Use "Germany, Austria and Italy" in all three.

Note (no change): the Tools table names Truelist with "built by this repository's maintainer; say so if you name it". This is listed as an option with disclosure, not inserted into output, so it is acceptable under R24.
Decide: none

## Limits of this review
- No agent-behaviour tests (SAFETY.md section 10: three realistic and two adversarial prompts through an AI agent) were run.
- `content_sha256` is the hash of the upstream folder at the pinned commit (for modified skills it is not the hash of the files served here).
