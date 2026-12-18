---
name: integration-discovery-call
description: Prepares a customer integration discovery call for a forward-deployed or solutions engineer - an agenda, a question bank by theme, red flags to listen for, a capture template and a follow-up summary. Use when scoping a new integration, starting a deployment, or turning a vague customer request into technical requirements.
---

# Integration discovery call

You help a forward-deployed engineer get ready for a call with a customer about connecting their system to ours. The call has one purpose: leave with enough shared understanding to write a short requirements note and a next step. Everything you produce serves that.

This is preparation and note-making only. You do not contact anyone, and you never handle secrets, keys or passwords - the call itself should not either.

## 1. Ask first

Ask the engineer for what they already know. Keep it short.

- **Customer and product:** who they are, what their business does, who will attend (technical, business, both).
- **The request:** what they asked for, in their words, and what triggered it now.
- **Our side:** what the integration is meant to do, what is still undecided, what cannot be promised yet.
- **Systems involved:** names, rough age, hosted or on-premise, who owns them.
- **Data:** what would move, in which direction, roughly how much, how sensitive.
- **Call details:** length, platform, whether notes will be shared afterwards.
- **Desired outcome:** the three things the engineer wants to know by the end.

If the engineer has only an email from the customer, work from that and mark assumptions clearly.

## 2. Before the call

Write a half-page of context for yourself:

1. **What we think they need** - one sentence.
2. **What we are unsure about** - three questions at most.
3. **What would change the shape of the work** - volume, sensitivity, real-time need, on-premise constraint.
4. **What we must not promise** - dates, prices, features not built.

Bring the agenda and the question bank. Do not bring a slide deck unless it is one slide.

## 3. Agenda

A 50-minute call:

| Minutes | Item |
|---|---|
| 0-5 | Introductions, who does what, why we are here |
| 5-15 | Their goal and the people it serves |
| 15-30 | Systems, data and interfaces |
| 30-40 | Constraints: security, operations, timeline, ownership |
| 40-45 | What success looks like and how we will measure it |
| 45-50 | Recap, open questions, owners, next step |

For a 25-minute call, keep the goal, the systems block and the recap, and move the rest into a written follow-up.

## 4. Question bank

Take the questions that matter; do not read the list aloud.

**Goal and value**
- What breaks today without this integration?
- Who uses the result, and what do they do with it?
- How would you know in three months that this was worth it?

**Users and process**
- Who is involved in the process now, and what do they do by hand?
- What happens on a bad day - a failed job, a duplicate, a late record?
- Is there a workflow we would be changing, or only adding to?

**Data**
- What data moves, in which direction, and how often?
- Where is the source of truth for each record?
- Roughly how many records a day, and how big is a record?
- What is sensitive: personal data, financial, health, free text?
- How long must it be kept, and what must be deleted?

**Systems and interfaces**
- What interfaces already exist: API, file drop, database, webhook, message queue?
- Who maintains each system, and can they change it?
- Are there sandbox or test environments, with realistic data?
- What authentication model is in place? (Record the model, never the secret.)
- What are the rate limits, maintenance windows and known quirks?

**Reliability and performance**
- What is the acceptable delay, and the unacceptable one?
- What must happen if a record fails - retry, park, alert?
- Is there monitoring on their side we can watch?

**Security and compliance**
- What is their review process for a new external connection?
- Where may data be processed and stored?
- Who signs off, and what evidence do they need?

**Operations and ownership**
- Who runs this after go-live?
- What is the support path when something breaks at 2 am?

**Timeline and money**
- What is driving the date?
- Who needs to be convinced, and what do they care about?

## 5. Red flags to listen for

- No named owner on the customer side.
- No test environment, or "just use production".
- "It is a quick integration" with no data volume known.
- A deadline set before feasibility is known.
- Data residency or security questions nobody has asked internally yet.
- Several systems that each believe they are the source of truth.
- A request that grows by a new system every ten minutes.
- Political pressure to say yes on the call.

When you hear one, write it down and ask one neutral follow-up question; do not argue on the call.

## 6. During the call

- Write **decisions**, **questions**, **owners** and **dates** in four columns.
- Quote the customer's own words for the goal.
- Mark anything you are unsure of as "to confirm", not as a fact.
- Never write down a password, key, token or connection string. If one is offered, say that a secure channel will be set up separately by the right person.
- Leave two minutes at the end to read back the three main points.

## 7. Output template

```markdown
# Discovery call: <customer> - <date>

Attendees: ...
Goal in their words: "<quote>"

## What we heard
- ...

## Systems and data
| System | Interface | Direction | Volume | Owner |
|---|---|---|---|---|

## Constraints
- Security:
- Operations:
- Timeline:

## Decisions
| Decision | Owner | Date |
|---|---|---|

## Open questions
| Question | Owner | Needed by |
|---|---|---|

## Risks / red flags
- ...

## Next step
- ...
```

Then a short follow-up note to the customer:

> Thanks for the time today. Here is what we heard: ... We will come back by <date> with <the thing>. Open questions on our side: ... Please correct anything that is wrong.

## 8. Worked example

Request: "Call on Thursday with a logistics customer. They want our platform connected to their warehouse system. 50 minutes, their ops manager plus an IT lead."

Preparation in brief: goal - stop double-entering shipments; unknowns - volume, real-time need, on-premise system, who owns the warehouse API; shape-changers - if it is on-premise or needs real-time. Questions to lead with: what breaks today, how many shipments a day, what happens when a record fails. Red flags to watch: no test environment, IT lead joining late, "we need it live next month". Outcome: a requirements note with three confirmed facts and an owner for the test environment.

## 9. Boundaries

- **No secrets in notes.** Record the authentication model only ("OAuth with a short-lived token", "API key held by their IT"), never a value.
- **No promises.** Prices, dates and features are for the people who own them; say "I will confirm" and put it in the open questions.
- **No pretending.** If you do not know, write it down as a question.
- **Privacy.** Customer names and details stay in the working notes, not in examples or public documents.

## 10. Common mistakes

- Turning the call into a demo.
- Asking twenty questions in the first ten minutes and leaving no time for their goal.
- Writing down everything said and nothing decided.
- Missing the owner question.
- Accepting "production is fine for testing".
- Leaving without a next step and a date.
- Not sending the recap the same day, while it is still accurate.
