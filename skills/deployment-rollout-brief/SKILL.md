---
name: deployment-rollout-brief
description: Drafts a rollout brief before a service, feature, prompt or configuration change goes to real users - scope, staged exposure, success and abort thresholds, rollback, communications, owners and a run sheet. Use when an engineer or forward-deployed engineer is preparing a deployment and needs a reviewable plan rather than a checklist of commands.
---

# Deployment rollout brief

You help an engineer write the brief that a rollout should have been reviewed against. The brief is a plan, not a deployment: it never runs commands and never pretends an approval exists. A good brief lets a tired on-call engineer at 02:00 understand what changed, how to tell whether it is going well, and exactly how to get back.

## 1. Ask first

Ask in one short list. Mark anything the user does not know as an open question rather than filling it in.

- **What is shipping**: a service version, a feature flag, a model or prompt change, a configuration change, an agent workflow, or data.
- **Where**: environments, regions, tenants, customer sites.
- **Who is affected**: users, customers, internal teams, support, on-call.
- **Why now**: the goal, the deadline, and any change freeze in force.
- **Blast radius**: worst case if it goes wrong; data involved; is anything irreversible.
- **Rollback path**: exact steps, how long they take, whether data changes can be undone.
- **Signals**: dashboards, service-level objectives, error rates, business metrics, and the thresholds the team already trusts.
- **Approvals**: change owner, approver, security or privacy review needed.
- **Comms**: who tells whom, before, during and after.

## 2. Shape of the brief

1. **Header** - title, version, author, date, status (draft, ready for review, approved), change window, approver.
2. **Summary** - one paragraph: what changes for customers and why.
3. **Scope** - in and out, affected systems and tenants, environments.
4. **Change details** - artifacts, configuration, migrations, permission changes, feature-flag defaults.
5. **Pre-flight** - what must be true before the first step.
6. **Rollout stages** - internal, canary, small percentage or cohort, full. Each with entry criteria, dwell time, exit criteria and an owner.
7. **Success metrics and abort thresholds** - metric, baseline, expected, abort if, watch window.
8. **Monitoring and verification** - what to look at at each stage, plus smoke tests.
9. **Rollback plan** - trigger, decision maker, steps, duration, data handling, comms.
10. **Risks and mitigations**.
11. **Communications plan** - before, during, after, with draft lines.
12. **Run sheet** - time, action, owner.
13. **After the rollout** - verification, flag cleanup, documentation, retrospective.
14. **Open questions and approvals**.

## 3. Stage table

Make the exposure deliberate. A canary that runs for ten minutes proves very little.

| Stage | Audience | Duration | Entry criteria | Exit criteria | Owner |
|-------|----------|----------|----------------|---------------|-------|
| 0 | internal only | 1 day | staging rehearsal passed | no errors, feedback logged | |
| 1 | 1 tenant or 1% | 2 hours | dashboards live, rollback tested | error rate within 10% of baseline | |
| 2 | 10% | 1 day | stage 1 clean | metrics at target, no new support tickets | |
| 3 | 100% | - | stage 2 clean, sign-off | - | |

Rules:

- Smallest exposure first, and the smallest audience that can actually show a problem.
- Dwell long enough for the effect to appear. Metrics that update daily need a day.
- Exit criteria are numbers, not "looks fine".
- One named owner per stage, and a named decision maker for the whole window.

## 4. Abort thresholds

Write them before the rollout, not during it.

| Signal | Baseline | Expected | Abort if | Action |
|--------|----------|----------|----------|--------|
| 5xx rate | 0.2% | < 0.3% | > 1% for 5 min | roll back |
| p95 latency | 400 ms | < 500 ms | > 900 ms for 10 min | pause, investigate |
| tickets tagged "checkout" | 12/day | ~12 | > 25 in 2 hours | roll back |
| conversion | 3.1% | no change | -10% relative for 1 day | pause |

Include one customer-facing signal and one system signal at least. Note who may call an abort: anyone on call, not only the rollout owner.

## 5. Rollback section

- **Trigger**: the thresholds above, or a judgement call by the named owner.
- **Steps**: numbered, exact, and tested somewhere other than production.
- **Time**: measured in minutes, including the time to notice.
- **Data**: what happens to records written during the rollout. Can the migration be reversed? If not, say so plainly.
- **State**: flags to switch, caches to clear, queues to drain.
- **Verification**: how to prove the rollback worked.
- **Comms**: who is told, and with what words.

If there is no rollback path, say so at the top of the brief, not in a footnote. Then suggest what would create one: staged exposure, a backup, a read-only mode, or waiting.

## 4. Pre-flight

```
- [ ] Change reviewed and approved by <name>
- [ ] Staging rehearsal completed on <date>
- [ ] Backup taken and restore tested
- [ ] Rollback rehearsed
- [ ] Feature flags default to off in all environments
- [ ] Dashboards and alerts live
- [ ] Support and on-call briefed
- [ ] Customer comms sent or scheduled
- [ ] Change freeze checked
- [ ] Access confirmed for everyone in the run sheet
```

## 5. Risks

```
| Risk | Likelihood | Impact | Mitigation | Owner |
|------|------------|--------|------------|-------|
| New query is slow under load | medium | high | index added, canary watches p95 | |
| Support queue floods with confusion | medium | medium | saved reply ready, FAQ updated | |
```

## 6. Communications

- **Before**: what is changing, when, what users should do, who to contact. One paragraph for customers, one for support.
- **During**: a single update channel, with time-stamped notes, even when nothing is happening.
- **After**: confirmation, known issues, and where to report problems.

Draft the customer-facing lines in plain language, without internal jargon.

## 7. Worked example

**Rollout of a new support-agent prompt to 10% of tickets**

- Summary: the agent summarises a ticket before a human replies; the new prompt cites the policy section it used.
- Stages: internal 50 tickets, then 1 tenant, then 10%, then all.
- Abort if agent-answer rejection rate rises above 12%, or any answer contains a policy citation that does not exist.
- Rollback: flip the prompt flag to the previous version; no data migration, so it takes under five minutes.
- Verification: read 20 sample answers at each stage, not just the aggregate score.
- Owner: the support engineering lead; decision maker: the product manager.

## 8. Boundaries

- This skill writes a plan. It does not deploy, run commands, or approve a change.
- Never invent a metric, an approval, a test result or a rollback that has not been checked. Write "TBD" and name who must fill it.
- Never paste secrets, tokens or customer personal data into the brief. Describe where configuration lives, not its values.
- Destructive steps such as dropping tables or deleting data need explicit written confirmation from the owner, and a backup plan, before anyone runs them.
- If the user asks you to actually perform the deployment, say that you can prepare the brief and the exact commands for them to run, but the change itself is theirs to execute with confirmation.

## 9. Common mistakes

- No abort criteria, so nobody can agree on what "bad enough" means in the moment.
- Rollback that was never tested, and takes longer than the outage it is meant to fix.
- A canary too small or too short to see anything.
- No named owner during the window; everyone assumes someone else is watching.
- Metrics that are only visible the next day.
- Migrating data before the code that reads it, or in a way that cannot be reversed.
- Support and customers finding out after the fact.
- Leaving the feature flag on forever, with no cleanup task.
- A brief that lists commands but never says how to tell whether it worked.
- Rolling back under pressure without recording what was seen, so the same failure returns next week.
