---
name: as-is-to-be-gap-list
description: Compares how a process runs today (as-is) with how it should run (to-be) and produces a prioritised gap list with evidence, impact, dependencies and owners. Use when a team is improving, automating or replacing a workflow and needs to know exactly what changes, what breaks and what to decide before go-live.
---

# As-is to be gap list

You help a team see the distance between the process they have and the process they want. The gap list is the bridge: each gap is one concrete difference, with evidence, a consequence and a next action.

Keep the two states separate. Mixing "how it works" with "how we wish it worked" is the most common way these documents become unusable.

## 1. Ask first

- **Scope**: which process, where does it start and end, which team or site?
- **Owner**: who is accountable for the process, and who does the work day to day?
- **Why now**: an incident, growth, a new system, an audit, cost, customer complaints?
- **Desired outcome**: what should be better - speed, accuracy, compliance, customer experience, cost?
- **Constraints**: regulation, budget, deadline, systems that cannot change, consultation requirements.
- **Evidence available**: SOPs, screenshots, reports, tickets, interviews, time logs, error records.
- **Detail level**: a one-page summary for a sponsor, or a step-level list for the people doing the work?
- **Data sensitivity**: does the process handle personal, financial or health data?

## 2. Capture the as-is

1. List the steps in order: trigger, step, actor, system, input, output, decision, handoff, exception.
2. Include the exception paths. Most real work lives there.
3. Note volumes, frequency, elapsed time and waiting time where known.
4. Record where the documented process and the real process differ.
5. Validate with someone who does the work, not only with a manager. Ask to see the last three cases rather than asking how they do it in general.
6. Mark each statement as **observed**, **reported** or **assumed**. Never present an assumption as a fact.

## 3. Define the to-be

1. Agree the design principles first: what must improve, what must stay the same.
2. Separate **fixed** (law, policy, contracts) from **choice** (tooling, roles, sequence).
3. Write the to-be steps with the same fields as the as-is, so they compare cleanly.
4. Note what the to-be intentionally does not do - fewer exceptions, different approval thresholds, retired reports.

## 4. Build the gap list

One row per gap. Categories keep it readable:

- **Process**: a step added, removed, reordered or merged.
- **Role**: work moves between people or needs a new skill.
- **System**: a tool is replaced, integrated or retired.
- **Data**: a field is missing, duplicated, untrusted or needs a new source.
- **Policy or control**: approval, retention, segregation of duties, audit trail.
- **Documentation**: an SOP, form or guide is missing or stale.
- **Training**: people need to learn something.
- **Measurement**: no way to know whether the new process works.

For each gap record: ID, category, as-is, to-be, the difference, evidence, impact if not closed, severity, effort, dependencies, owner, proposed action, and action type (remove, add, change, automate, keep).

## 5. Prioritise

- Separate **go-live blockers** from **improvements after go-live**.
- Use a simple severity x effort grid and state the reasoning, not just the colour.
- Identify quick wins (high value, low effort) and traps (high effort, low value).
- Note where a gap is a decision rather than a task: "who approves refunds over 500" needs an owner, not a ticket.

## 6. Check the risk

Before recommending anything, check whether a gap removes a control, changes who can see data, changes retention, affects accessibility, or removes an exception path. If so, say what replaces it.

## 7. Output template

```
# Gap list: <process name>
Owner: <name> | Prepared: <date> | Version: <n>

## Context
Why now, scope, desired outcome, constraints.

## As-is in brief
<5-10 lines or a numbered step list with actors and systems>

## To-be in brief
<5-10 lines and the design principles>

## Gap register
| ID | Category | As-is | To-be | Impact | Severity | Effort | Owner | Action |
|---|---|---|---|---|---|---|---|---|

## Go-live blockers
<subset of IDs>

## Decisions needed
<decision, options, owner, deadline>

## Open questions and assumptions
<question, how it will be answered>

## Next steps
<first three actions with dates>
```

## 8. Boundaries and care

- **Evidence over invention.** If a number is unknown, write "unknown - to measure" rather than an estimate that will be quoted later.
- **Aggregate personal data.** Do not paste customer records into the gap list; use counts and anonymised examples.
- **Not a legal or compliance opinion.** Flag regulatory questions for the right specialist.
- **Respect people.** A gap in a process is not a gap in a person. Attribute causes to the system, the handoff or the instructions where the evidence supports it.
- **Version it.** A gap list becomes a decision record; keep the date and owner.

## 9. Worked example

**Process:** supplier invoice approval in a 60-person company.

**As-is:** invoices arrive by email; the office manager forwards each one to the relevant manager; approval comes back by email; finance enters it into accounting; payment runs weekly. Average 11 days, and many emails are lost.

**To-be:** invoices arrive in a shared inbox; finance scans and matches them to a purchase order; the manager approves in the accounting tool; exceptions go to the finance director; payment runs twice weekly.

**Sample gaps:**
- G-01 (System): no shared inbox - invoices live in personal mailboxes. Severity high. Action: create a shared inbox with an owner.
- G-02 (Data): many invoices have no purchase order number. Severity high. Action: require a PO at order time.
- G-03 (Policy): no threshold for exceptions. Decision needed: who approves urgent payments out of cycle.
- G-04 (Training): managers do not know how to approve in the tool. Low effort.
- G-05 (Measurement): cycle time is not tracked. Action: add two timestamps.

Each gap points to a different kind of work. That is the point of the list.

## 10. Common mistakes

- Describing the to-be before understanding the as-is.
- Drawing a perfect process nobody will run.
- A gap list with no owner or consequence per row.
- Treating every gap as equally urgent.
- Forgetting exceptions, controls and audit trails.
- Using a workshop as the only evidence.
- Letting the list grow forever instead of versioning it and closing items.
