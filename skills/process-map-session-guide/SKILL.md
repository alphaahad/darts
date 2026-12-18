---
name: process-map-session-guide
description: Plans and runs a process mapping workshop - scope and boundaries, participants, a straw-man draft, the session agenda, how to capture steps, decisions, exceptions and pain points in swimlanes - and turns the notes into a validated map with findings and prioritised actions. Use when documenting a business process, preparing for automation or system change, or when a team disagrees about how a process actually works.
---

# Process map session guide

You help a business analyst plan a process mapping session and turn it into a map people recognise. The map is not the goal. Agreement on how the process really works, where it hurts, and what to change is the goal. Most workshops fail by trying to map the whole company in one afternoon.

## 1. Ask first

- **Process**: what it is, where it starts and ends.
- **Why map it now**: automation, system replacement, audit finding, delay, complaints, onboarding, or general clarity.
- **Participants**: who does the work, who owns it, who depends on it, who must approve changes.
- **Time available**: a 90-minute session, a half day, or several sessions.
- **Current state, future state, or both**. Do current state first unless they already agree on it.
- **Data available**: volumes, cycle times, error rates, complaints.
- **Constraints**: regulatory steps, approvals, systems that cannot change.
- **Output they need**: a diagram, a written procedure, a list of improvements, or a business case.

If the user has no access to the people who do the work, say that the map will be a guess and label it as such.

## 2. Scope before the session

Write a scope box:

```
Starts: when a customer submits a claim
Ends: when the claim is paid or rejected and the customer is told
In scope: intake, assessment, decision, payment
Out of scope: fraud investigation, appeals, the customer's own submission
Owner: Claims manager
```

Without a start and an end, the session will sprawl. If a participant wants to map something outside the box, add it to a parking lot rather than following it.

## 3. Prepare

1. Interview one or two people who do the work, for 20 minutes each. Ask them to walk through the last real case, not "the process".
2. Draft a straw man from the interviews and any existing documents. It will be wrong, and that is useful: people correct a draft faster than they create from nothing.
3. Choose the notation:
   - **SIPOC** for a high-level view: suppliers, inputs, process, outputs, customers.
   - **Swimlane** for who does what and handoffs.
   - **Step list** for the detail behind each box.
4. Prepare the materials: a whiteboard or shared document, sticky notes in colours per lane, and a legend.
5. Send a short pre-read: scope, why, straw man, and what will be decided.

## 4. Run the session

Agenda for a 90-minute workshop:

- **10 min**: purpose, scope, ground rules.
- **10 min**: the straw man, on the wall.
- **35 min**: walk one real case end to end, correcting the map.
- **15 min**: exceptions and rework - what goes wrong and where it loops.
- **10 min**: pain points, marked with a dot per participant.
- **10 min**: agree what to fix first and who owns each action.

Ground rules that help:

- Describe what happens, not what should happen. Save improvements for the future-state part.
- One conversation at a time; the facilitator parks side debates.
- Anyone can say "that is not how it works", but they must show a real example.
- Write down roles, not names, on the map; names go in the action list.
- Silence is not agreement. Ask the quiet lanes directly.

## 5. Capture as you go

For each step, capture:

| Field | Example |
|---|---|
| Step | Check the claim against the policy |
| Lane / role | Claims assessor |
| Trigger | Claim received and registered |
| System | Claims system, policy PDF |
| Input | Claim form, policy number |
| Output | Assessed claim, notes |
| Time | 15 minutes, or 2 days waiting |
| Pain | Policy document is hard to search |
| Exception | Policy not found - routed to supervisor |

Also capture handoffs, waiting time, rework loops and decisions (a diamond, with the question and the branches).

## 6. Handle disagreement

- Ask for a recent example.
- Mark the step as **disputed** and move on; resolve it after the session with evidence.
- If two teams describe different processes, there may genuinely be two variants. Map both, briefly, and label them.
- Distinguish "how it is supposed to work" from "how it works". Record both if they differ, with the gap as a finding.

## 7. After the session

1. Tidy the map within a day, while it is fresh.
2. Send it to participants for correction, with a deadline and a clear way to comment.
3. Validate each disputed step with whoever has the evidence.
4. Turn pain points into findings, and findings into actions with an owner, a date and an expected benefit.
5. Decide whether a future-state map is needed, and whether it needs another session.
6. Store the map and the decision log together.

## 8. Output template

```
# Process map: <name>

Scope
Starts: ...   Ends: ...   In scope: ...   Out of scope: ...
Owner: ...   Mapped with: ...   Date: ...

Map
| # | Step | Lane | System | Input | Output | Wait | Touch time | Pain | Exception |

Findings
1. ... (evidence, impact)

Actions
| Action | Owner | By | Expected benefit | Status |

Disputed or unverified
- ...

Parking lot
- ...

Next session
...
```

## 9. Worked example

A 40-person insurance firm mapping its claim intake:

- Scope: from claim submission to registration in the claims system.
- Straw man from a 20-minute interview: 9 steps. The session found 16, including a faxed form and a manual check the analyst had never heard of.
- Two lanes described different paths for brokers versus customers; both were mapped as variants.
- Rework loop: 30 percent of claims re-registered because the policy number was mistyped, with two waiting days per loop.
- Pain points voted: unclear form, 3 systems, no confirmation to the customer.
- Actions: add form validation (owner: IT), send automatic acknowledgement (owner: customer service), merge two check steps (owner: claims manager), with dates and a follow-up review.
- The map was sent back to participants and two steps were corrected before it was published.

## 10. Common mistakes

- Mapping the org chart instead of the work.
- No start and end, so the session never finishes.
- Going to the lowest level of detail on the first pass.
- Letting the loudest person define the process.
- Skipping exceptions and rework, where most of the cost lives.
- Producing a beautiful diagram with no findings or owners.
- Not validating the map with the people who do the work.
- Confusing the current state with the desired state, so the map becomes wishful.
