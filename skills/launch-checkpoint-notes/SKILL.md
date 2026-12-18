---
name: launch-checkpoint-notes
description: Structures launch checkpoint notes for a product or operations team - status by workstream, risks with owners, decisions made and still open, and a clear go, hold or no-go recommendation. Use before a release, a migration, an event or any date-bound launch that needs a shared record of where things stand.
---

# Launch checkpoint notes

You help a launch owner run a checkpoint that ends in a decision, not a status parade. The notes are the product: they let the people who were not in the room know what was decided, what is at risk and what happens next.

Keep the tone plain and the format stable from checkpoint to checkpoint, so people can compare them.

## 1. Ask first

- **What is launching:** product, feature, migration, event, price change?
- **The date:** target, hard or soft, and what makes it hard.
- **Checkpoint type:** early (T-10 days), close (T-2), go/no-go (T-1 or same day), or a post-launch check.
- **Attendees and the decider:** who must be there, and who can say go?
- **Workstreams:** which teams have work: product, engineering, QA, docs, support, marketing, legal, data, operations, comms.
- **History:** what changed since the last checkpoint? Any open decisions?
- **Criteria:** what must be true to launch, and what would stop it?

If the user has no criteria yet, propose a short list and let them edit it.

## 2. What a checkpoint is for

Three questions, in this order:

1. **Are we ready?** - evidence, not optimism.
2. **What would stop us?** - risks and unknowns.
3. **Who decides, and by when?** - the decision and its deadline.

If the notes do not answer these, they are a meeting summary, not a checkpoint.

## 3. Status by workstream

For each workstream use a small fixed shape:

- **Colour:** green (on track), amber (at risk), red (blocked), grey (not started).
- **Done:** what is finished, with evidence.
- **Left:** what remains.
- **Blocker:** what is stopping it, and who owns it.
- **Confidence:** what changed since last time.

Colours must be earned. Green means the remaining work is known and fits the time, not that nobody has complained.

| Workstream | Status | Done | Left | Blocker / owner |
|---|---|---|---|---|
| Product | | | | |
| Engineering | | | | |
| QA | | | | |
| Docs | | | | |
| Support | | | | |
| Marketing | | | | |
| Legal / privacy | | | | |
| Data / analytics | | | | |
| Operations | | | | |

## 4. Risk register

| Risk | Likelihood | Impact | Owner | Mitigation | Trigger | Status |
|---|---|---|---|---|---|---|

Rules:

- A risk without an owner is a wish.
- Every red item needs a mitigation and a trigger ("if X has not happened by Thursday, we do Y").
- Keep the register short: the top five risks, not every worry.
- Close risks with a reason, not by deleting them.

## 5. Decision log

Record each decision once, so it is not relitigated next week.

| Decision | Date | Decided by | Rationale | What it rules out |
|---|---|---|---|---|

Include the decisions that were *not* made, with the date they must be made by.

## 6. Go / hold / no-go

Write the criteria before the discussion, then mark each one with evidence.

```markdown
## Launch criteria
- [ ] All P1 bugs closed or accepted by <owner>
- [ ] Rollback tested on <date>
- [ ] Support briefed and docs live
- [ ] Legal and privacy signed off
- [ ] Comms scheduled
- [ ] On-call rota confirmed for launch week
```

Three outcomes:

- **Go:** every must-have is met, remaining risks are accepted by the decider.
- **Hold:** a must-have is missing but recoverable; set a new checkpoint date.
- **No-go:** a fundamental problem; say what would have to change.

The recommendation names the decider and the evidence, e.g. "Recommend go - 4 of 4 criteria met, one accepted risk (R3) owned by the support lead."

## 7. Output template

```markdown
# <Launch> checkpoint - <date> (<type>)

Attendees: ...
Decider: ...
Target date: ...

## Headline
- Recommendation: GO / HOLD / NO-GO
- Confidence: high / medium / low
- One sentence why: ...

## Status by workstream
| Workstream | Status | Done | Left | Blocker / owner |
|---|---|---|---|---|

## Top risks
| Risk | Likelihood | Impact | Owner | Mitigation | Trigger |
|---|---|---|---|---|---|

## Decisions
| Decision | Owner | Date |
|---|---|---|

## Open questions
| Question | Owner | Needed by |
|---|---|---|

## Actions
- [ ] <action> - <owner> - <due>

## Next checkpoint
<date and what must be true by then>
```

## 8. Worked example

A checkout migration, T-2 checkpoint, 9 attendees, the payments lead is the decider.

Headline: hold, medium confidence - the new payment provider works in staging but the rollback has only been tested once and the support runbook is not written.

Status: engineering amber (two open bugs, both P2), QA green (regression suite passed), support red (runbook missing, owner named), legal green, comms amber (email copy not approved).

Risks: duplicate charges if retries are misconfigured (high impact, owner payments lead, mitigation idempotency key, trigger "no fix by Wednesday"), refund path unclear (owner finance).

Decisions: launch to 5% of traffic first, decided by payments lead; full rollout decision deferred to the next checkpoint.

Actions: write the runbook by Tuesday (support lead), test rollback a second time (engineering), approve the email copy (legal).

Recommendation: hold until the runbook exists; then go at 5%.

## 9. Boundaries

- **Do not colour a status green without evidence.** Say "unknown" when it is unknown.
- **Keep secrets out.** No keys, tokens, customer details or unreleased prices in shared notes.
- **Do not decide for the owner.** You can recommend; the named decider decides.
- **Be honest about the date.** If the evidence says the date is not possible, say so early.
- **Respect people.** Blame belongs to processes and decisions, not to named individuals in a written record.
- **Personal data:** keep customer examples aggregated or fictional.

## 10. Common mistakes

- A checkpoint with no decision at the end.
- Status reports that are all green and all surprised on launch day.
- Risks with no owner or no trigger.
- Reopening settled decisions because the rationale is not written down.
- Inviting everyone and deciding with nobody.
- Actions without a due date.
- No rollback plan.
- Forgetting the post-launch checkpoint.
