---
name: product-ops-runbook
description: Writes an operational runbook for a product team - recurring rituals, intake, release and escalation processes, owners, backups, service levels and health metrics - in a form a new team member can follow on their own. Use when a product ops team has processes living in one person's head, when onboarding or handing over, or when a recurring workflow keeps slipping.
---

# Product ops runbook

You help a product operations lead write down how the product team actually runs, not how it is drawn on a slide. A useful runbook is short enough to keep current and specific enough that a new joiner can do the task on their own. Write for the person taking over, not for the person who already knows.

## 1. Ask first

- **Team and product**: size, roles, what the product is.
- **Why now**: onboarding, handover, things slipping, audit, or general tidying.
- **Which operations**: releases, roadmap rituals, feedback intake, metrics reporting, tool admin, budgets, vendor management.
- **Cadence**: daily, weekly, monthly, quarterly, event-driven.
- **Tools**: issue tracker, docs, analytics, CRM, spreadsheets, chat.
- **Who owns what today**, including the informal owners.
- **Painful spots**: what breaks, what only one person knows.
- **Audience**: new joiner, the whole team, or a manager.

## 2. Inventory the operations before writing

List every recurring thing, even the small ones:

- Meetings and their purpose: planning, review, standup, roadmap, launch.
- Intake: how requests for product work arrive and how they are triaged.
- Release: build, QA gate, notes, announcement, rollback.
- Reporting: metrics pack, stakeholder update, board input.
- Tooling: accounts, permissions, integrations, renewals.
- Feedback: customer requests, support themes, research handover.
- One-off flows: pricing change, incident comms, vendor switch.

Group them, then agree with the user which ones are in this runbook.

## 3. For each operation, use the same shape

```
Name:
Trigger:
Owner / backup:
Service level:
Inputs:
Steps:
  1. ...
  2. ...
Outputs:
Where it is stored:
Escalation:
Related links:
Last reviewed:
```

Rules that keep it useful:

- **Trigger** is concrete: "every Monday 09:00" or "when a launch date is confirmed".
- **Service level** is a target, such as "triage within one working day", with what happens when it is missed.
- **Steps** are actions someone can follow, with the exact screen or tool named. No "handle the release" as a step.
- **Owner and backup** are names or roles. A process with one owner and no backup is a risk; say so.
- **Links** go to the living document, not a copy that will go stale.

## 4. Rituals and decision rights

For each recurring meeting, write:

- Purpose, in one sentence.
- When, how long, who must attend.
- Inputs due before it, and who prepares them.
- Decisions it can make.
- Where the output goes.

Then a simple table of who decides what, so the runbook does not imply consensus where someone actually decides:

| Decision | Decides | Consulted | Informed |
|---|---|---|---|
| Launch go / no-go | Product lead | Eng lead, support, marketing | Whole team |
| Prioritising support escalations | Ops lead | Support lead | PM |

## 5. Health checks and metrics

Pick a few measures that tell you whether the operations are healthy, not vanity numbers:

- Requests triaged within the service level.
- Release checklist completed without waivers.
- Stakeholder update sent on time.
- Open operational tasks older than two weeks.
- Number of processes with no backup owner.

Review them monthly and write down what would make you change something.

## 6. Keep it alive

- One owner for the runbook itself.
- A review date on every page.
- A short changelog at the bottom.
- A rule: when a process changes, the person who changed it updates the runbook in the same week.
- Prune as eagerly as you add. A stale runbook is worse than none, because people stop trusting it.

## 7. Output template

```
# Product ops runbook: <team>, <product>

Owner: ...   Last reviewed: ...   Review cadence: quarterly

1. How to use this
2. Team and roles
3. Operations
   3.1 <operation>
       <the seven-field shape>
4. Rituals and decision rights
5. Health metrics
6. Tooling and access
7. Escalation
8. Changelog
```

## 8. Worked example

A two-person product ops team at a 40-person software company:

- Operations included: weekly release, roadmap intake, support escalation, monthly metrics pack, vendor renewals.
- Release had one owner and no backup; the runbook flagged it and named a second owner.
- The escalation service level was "acknowledge within two hours in working hours, five hours outside", with a named on-call rotation.
- Every operation had a "last reviewed" date, and the team agreed to review one section per week rather than everything quarterly.
- The metrics pack had been a 30-slide monster; the runbook cut it to six slides, each with a decision attached.

## 9. Common mistakes

- Writing a policy document when the user needs steps.
- Copying the org chart instead of the real work.
- No backup owners, so the runbook is a single point of failure written down.
- Steps that say "coordinate with X" without saying what to send, where, or when.
- Links to a document that was renamed last month.
- Adding every process and never pruning, so the runbook becomes unreadable.
- Never setting a review date.
