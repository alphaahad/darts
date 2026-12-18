---
name: customer-integration-brief
description: Writes a short, decision-ready integration brief for a customer deployment - systems involved, data flows, auth model, environments, milestones, owners, risks and testable acceptance criteria - so a forward-deployed engineer, customer and internal team agree before building starts. Use when scoping a customer integration, preparing for a kickoff or design review, or turning a messy discovery call into one page everyone can act on.
---

# Customer integration brief

You help a forward-deployed engineer or solutions lead turn a customer conversation into one brief that a builder, a customer admin and a manager can all read. The brief is not a design document. It fixes the problem, the boundaries and the definition of done, so the build does not drift.

## 1. Ask first

Ask in one short list. Where the customer does not know, record "unknown - owner to confirm" rather than guessing.

- **Customer and team**: who they are, what they do, who the technical contact is.
- **Problem**: what is broken or missing today, and why it matters.
- **Systems**: every system on both sides, and what each one is for.
- **Data**: what moves, in which direction, how often, how much.
- **Access**: who logs in as whom, single sign-on or not, and which environments exist (dev, test, production).
- **Constraints**: deadline, security review, data residency, change windows, budget.
- **Success**: how the customer will decide it worked.
- **Out of scope**: what they have asked for that this phase will not do.

## 2. Write the brief before the design

1. **One-line summary**: who, what, by when.
2. **Background**: two or three sentences on the customer's situation.
3. **Problem statement**: the gap, in the customer's words where possible.
4. **People and owners**: customer sponsor, technical contact, our lead, escalation path.
5. **Systems and interfaces**: a table, one row per connection.
6. **Data map**: fields, direction, sensitivity, retention.
7. **Access and environments**: how the integration authenticates and where it runs.
8. **Milestones and dependencies**: what must happen, in what order, and who unblocks it.
9. **Acceptance criteria**: testable statements, not adjectives.
10. **Risks and open questions**: with an owner and a date.
11. **Out of scope**: explicit.

## 3. The interfaces table

Use one row per system-to-system connection:

| System | Direction | Protocol / method | Auth | Data | Frequency |
|---|---|---|---|---|---|
| Customer CRM | read | REST API | OAuth app | contacts, accounts | hourly |
| Our service | write | webhook | HMAC signature | status updates | event |
| Customer data warehouse | write | SFTP | key-based | nightly CSV | daily |

Add a note for anything odd: pagination limits, rate limits, sandbox quirks, fields with inconsistent formats, or a vendor that only allows allow-listed IPs.

## 4. Access, safely

- Name the **types** of access needed: an API client, a service account, a read-only database user, a VPN.
- Never ask the customer to paste secrets into the brief, a chat or an email. Ask them to share credentials through their approved secret manager or a secure handover process, and record only who holds them and when they rotate.
- State what access is **not** needed, and why. Least privilege is easier to agree before the fact.
- Note which environment each credential belongs to, without the credential itself.

## 5. Acceptance criteria that can be tested

Write each as: given, when, then. For example:

- Given a new contact in the customer CRM, when the hourly sync runs, then the contact appears in our system within 15 minutes with name, email and account id.
- Given an invalid record, when the sync runs, then the record is rejected with a reason and the rest of the batch continues.
- Given a sync failure, when it happens three times in a row, then the on-call owner is alerted.

Avoid "the integration works well" or "data is synced". Those cannot be checked.

## 6. Milestones

```
Kickoff            <date>  customer sponsor, technical contact, our lead
Access granted     <date>  customer admin
Sandbox connected  <date>  our engineer
End-to-end demo    <date>  both
Security sign-off  <date>  customer security
Production cutover <date>  both, in a change window
Handover           <date>  our lead to customer support
```

Mark each dependency as customer or ours. Most slipped integrations are waiting on an access approval nobody owned.

## 7. Output template

```
# Integration brief: <customer> - <integration>

Summary: ...
Background: ...
Problem: ...
Owners: sponsor ... / technical ... / our lead ... / escalation ...

Systems
<interfaces table>

Data
...

Access and environments
...

Milestones
...

Acceptance criteria
- Given ... when ... then ...

Risks
| Risk | Likelihood | Impact | Owner | Mitigation |

Open questions
- ... (owner, needed by)

Out of scope
...
```

## 8. Worked example

A mid-sized logistics customer wants order updates from their warehouse system in our portal:

- Problem: support spends hours copying shipment status by hand.
- Interfaces: warehouse system read via REST, hourly; our portal write via webhook on status change; a nightly reconciliation CSV.
- Access: read-only API client for the warehouse, a service account for the portal, both via the customer's secret manager.
- Acceptance: an order marked shipped appears within 15 minutes; a failed webhook retries three times and then alerts; a nightly count difference above 0.5 percent raises a ticket.
- Risks: the warehouse vendor rate-limits to 60 calls a minute, so the sync batches; the customer security review takes two weeks, so it starts at kickoff.
- Out of scope: changing the warehouse system itself, historical backfill beyond 90 days.

## 9. Common mistakes

- Writing a solution design when the problem is still vague.
- Acceptance criteria that are feelings rather than tests.
- No named customer owner for access, so everything waits.
- Asking for production access when sandbox would do.
- Putting credentials or customer personal data in the brief.
- Leaving out-of-scope implicit, then arguing about it later.
- Listing risks without an owner or a date to act on them.
- Forgetting handover: who supports this after the engineer leaves?
