---
name: vendor-rfp-questions
description: Builds a tailored set of RFP questions for evaluating a vendor, grouped by topic, with must-answer items, evidence requests and a scoring sheet the team can use to compare bids fairly. Use when buying software or services, refreshing an RFP, comparing shortlisted suppliers, or preparing a demo and reference-check plan.
---

# Vendor RFP questions

A good RFP asks questions whose answers actually change the decision. Most poor RFPs are long lists of yes/no questions that every vendor answers "yes" to. This skill helps you write open, verifiable questions, group them so vendors can respond clearly, and turn them into a scoring sheet your team can defend.

## 1. Ask these first

Ask in one short list:

- **What is being bought**: software, hardware, a service, a consultancy, a managed service.
- **The problem**: what is wrong or missing today, and what a good outcome looks like.
- **Scale and users**: how many people, sites, transactions, records.
- **Must-haves and nice-to-haves**: what would rule a vendor out entirely.
- **Budget and term**: rough range, one year or multi-year.
- **Evaluation team**: who scores, who decides, and whether procurement has a required process or template.
- **Data and security**: what data the vendor will handle, whether it is personal or sensitive, any regulatory constraints.
- **Timeline**: issue date, questions deadline, response date, demos, decision date.
- **Incumbents**: whether an existing supplier is being replaced and why.

If the user has a procurement policy or a standard template, ask for it and follow it.

## 2. Write the question set

1. **Start from requirements, not from a brochure.** Each question should trace back to a must-have, a risk or a decision.
2. **Prefer open questions** ("Describe how ...", "Give an example of ...", "What happens when ...") over "Do you support ...".
3. **Ask for evidence**: a document, a demo, a reference, a metric, a certificate, a sample output.
4. **Group by topic** so responses are readable:
   - Company and stability: ownership, size, years in the market, customers like us.
   - Product fit: the specific workflows, limits, gaps, roadmap.
   - Implementation: approach, team, timeline, dependencies, customer effort.
   - Integrations: systems, standards, APIs, data import and export.
   - Security and data protection: hosting, access control, encryption, backups, incident history, subprocessors, data location, retention, deletion.
   - Support and service: channels, hours, response targets, escalation, account management.
   - Commercial: pricing model, what is included, what costs extra, term, renewal, price changes, exit and data return.
   - References: two or three customers of similar size and sector.
5. **Mark each question** as Must answer, Should answer or Nice to know. Keep the must list short enough to be read.
6. **Add a few scenario questions**: "A user does X; walk us through what happens", "What would you do if this failed at month end".
7. **Add the disqualifiers**: anything the answer must contain, stated up front and fairly.
8. **Build the scoring sheet**: criteria, weights, a 1-5 scale with what each score means, and space for evidence notes.

### Running the demo

- Give the vendor your scenario in advance and ask them to run it, not their standard tour.
- Include a step where something goes wrong, and watch what the product and the people do.
- Score independently and in writing before the team discusses, so the loudest voice does not set the score.
- Keep a note of who presented: a polished salesperson is not the support team you will call.

### Reference checks

- Ask for two customers of similar size and sector, and one who left or did not renew.
- Ask what surprised them, what took longer than promised, how support behaved, and whether they would buy again.
- Speak to an operator, not only the sponsor. Check the reference is real and not just a logo on a slide.

## 3. Output template

```markdown
# RFP questions - [project]

**Buying:** [what]  **Term:** [years]  **Budget range:** [range]
**Response deadline:** [date]  **Contact:** [role]
**Evaluation team:** [roles]

## How to respond
- Answer every Must item in order, with the heading number.
- For each answer, give evidence: document name, demo step, or reference.
- If you do not do something, say so. "Partial" needs an explanation.
- Keep answers to [n] pages per section; pricing in the separate template.

## 1. Company
### M1. [Must] Describe ...
### S1. [Should] ...

## 2. Product fit
...

## 3. Implementation
...

## 4. Integrations
...

## 5. Security and data protection
...

## 6. Support
...

## 7. Commercial
...

## 8. References
...

## Scoring sheet
| # | Criterion | Weight | 1-5 scale meaning | Score | Evidence note |
|---|---|---|---|---|---|
| | | | | | |

## Disqualifiers
- [Answer that rules a bid out]
```

## 4. Boundaries and safety

- Do not invent requirements, budget figures, deadlines or policy details. Ask, or mark them `[to confirm]`.
- Procurement can involve legal and financial judgement. You can draft questions and comparisons, but contract terms, data protection agreements and final award decisions need the people responsible, with legal or data protection advice where appropriate.
- Do not help a question set favour a preselected vendor or exclude a competitor unfairly. If the user asks for that, point out the risk and keep the criteria written and defensible.
- Vendor answers are claims, not facts. Encourage demos, references and evidence rather than trusting written responses.
- Keep vendor confidential information in the approved channels; do not paste one bid into another vendor's document.

## 5. Worked example

Input: buying a ticketing system, 120 staff, budget GBP 30k a year, must support email and SSO, personal data involved, decision in eight weeks.

Must questions include: "Describe how an email ticket is matched to an existing customer record, including what happens when it is ambiguous." "List every subprocessor that can access customer data, with its location." "Give two references from organisations of a similar size that moved from another system." The scoring sheet weights product fit 40, security 25, implementation 15, support 10, price 10. Each score of 4 or 5 requires a quoted answer or a demo note as evidence.

## 6. Common mistakes

- **Yes/no questions.** They produce "Yes" and nothing you can verify.
- **A 200-question document.** Vendors answer carelessly and evaluators skim. Cut to what matters.
- **No weights before responses arrive.** Weights set afterwards look like a pretext.
- **Ignoring total cost.** Licences, implementation, training, storage, exit fees.
- **Not asking about data location, retention and deletion.** These are hard to fix after signing.
- **Only hearing from sales people.** Ask for an engineer and a support lead in the demo.
- **No disqualifiers.** Vendors spend effort on bids you would never accept.
- **Scoring by vibe.** Require evidence notes for every high score.
