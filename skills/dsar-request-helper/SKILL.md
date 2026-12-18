---
name: dsar-request-helper
description: Helps an organisation handle a data subject access request (DSAR) or a related privacy request - log it, plan the search across systems, spot exemptions and third-party data to review, and draft the response letter and record. Use when someone asks for their personal data, wants it corrected or erased, or when a privacy team needs a repeatable way to answer requests on time. Information only, not legal advice.
---

# Data subject request helper

A data subject request is a request from a person about their own personal data: to see it, correct it, delete it, port it, or object to its use. Many people say DSAR when they mean access, but the same workflow covers the wider set of rights. The work is mostly careful administration: identity, scope, search, review and a clear reply within the legal deadline.

**This skill gives information and drafting help, not legal advice.** Privacy law differs by country and state, deadlines and exemptions vary, and one unusual request can change the answer. For anything complex, sensitive, or contested, involve your data protection officer, privacy counsel or a qualified lawyer.

## 1. Ask these first

Ask in one short list:

- **Which law or region applies**: for example UK GDPR, EU GDPR, a US state privacy law, or another regime. If the user is unsure, ask where the organisation and the requester are located.
- **What the requester asked for**: access, copy, correction, deletion, portability, objection, restriction, or a mix. Include their exact words.
- **Who the requester is**: customer, employee, former employee, applicant, supplier contact, parent or agent acting for someone else.
- **When and how it arrived**: date, channel, and whether identity has been checked.
- **What data the organisation holds**: the main systems, including email, CRM, support tickets, HR records, payroll, shared drives and paper files.
- **Deadline and responsible people**: the deadline under the applicable law, who owns the request, and who signs off.
- **Sensitivities**: third-party data, legal privilege, an ongoing investigation, safeguarding, a vulnerable requester, or data that could harm someone if disclosed.
- **Whether anything has been done already**: acknowledgement, clarification, partial search.

## 2. Work through the request

1. **Log it**: reference, date received, channel, requester, type of request, deadline, owner. The clock often starts when the request arrives, not when it is read.
2. **Check identity, proportionately**: ask for enough to confirm the person, but do not demand excessive documents. An agent acting for someone needs evidence of authority.
3. **Clarify if genuinely needed**: if the request is very broad, ask what they are looking for, in plain words. Keep the request open while you wait; do not use clarification as delay.
4. **Acknowledge**: a short email confirming the request, the deadline, and anything you need from them.
5. **Scope the search**: list every place the person's data could live - databases, email mailboxes, shared drives, ticketing systems, call recordings, backups, paper files, notebooks, spreadsheets kept by individual teams. Include the mess: personal inboxes and local files often hold the data.
6. **Search and collect**: record system by system what was searched and what was found. Keep a search log; it is the evidence that the search was adequate.
7. **Consolidate and deduplicate**: one copy of each document, with a list of what was excluded and why.
8. **Review before disclosure**: third-party data, legal privilege, confidentiality of others, crime or safeguarding exemptions, data that would reveal another person's identity. Exemptions are legal judgements: send them to the DPO or counsel.
9. **Redact carefully**: remove only what the law justifies, not what is embarrassing or inconvenient.
10. **Draft the response**: a cover letter that explains what was found, what is included, what is withheld and why (where the law allows), correction or deletion done, and how to complain or ask for a review.
11. **Record and close**: what was disclosed, exemptions applied, who approved, date. Keep the record per your retention policy.
12. **Learn**: if the data was scattered or the deadline tight, note one fix for next time.

### If the request is complex

- **Extensions**: some laws allow a short extension for complex requests, with a reason and a notice to the requester. Check the local rule instead of assuming.
- **Very broad requests**: clarify what they are looking for, but keep the clock running and do not use clarification as delay.
- **Mixed requests**: split access from deletion. Deleting data can destroy the evidence needed for the access part.
- **Employee requests**: involve HR and legal early. Personnel files are full of third-party data.
- **Children**: both the child's rights and the parent's authority matter. Get advice.

### If the requester complains

- Explain the internal review route and the regulator's complaint route, in plain words.
- Keep every email and every version of the response.
- Never delete files after a complaint. Preserve the record and get legal involved.

### Working with the DPO or counsel

Give them the request, the search log, the list of items found, and the specific questions. Ask for a decision in writing, with the reason. Keep that note with the record.

## 3. Output template

```markdown
# Data subject request - [reference]

**Received:** [date]  **Deadline:** [date]  **Owner:** [name]
**Requester:** [name]  **Relationship:** [customer/employee/...]
**Request:** [access / correction / erasure / portability / objection]
**Identity checked:** [how, date]  **Acknowledged:** [date]

## Search log
| System or location | Searched by | Date | Results | Notes |
|---|---|---|---|---|
| | | | documents found | |

## Review
| Item | Included? | Reason if withheld or redacted |
|---|---|---|
| | | |

## Exemptions considered
- [Exemption] - [why it may apply] - [decision and who approved]

## Response letter (draft)
Dear [requester],

We write about your request of [date] for [request].
[What we found and what we are providing.]
[What we are not providing and the reason, in plain words.]
[What we have corrected, deleted or changed.]
[How to ask for a review or complain.]

Yours sincerely,
[name, role]

## Record
**Disclosed:** [summary]  **Withheld:** [summary]  **Approved by:** [name, date]
```

## 4. Boundaries and safety

- **Not legal advice.** Do not decide whether an exemption applies, whether a request is manifestly unfounded, or whether a fee may be charged. Set it out and route it to the DPO or legal.
- **Never help avoid a request.** Do not suggest deleting data, delaying, or narrowing the search to dodge disclosure. That can itself be a serious breach.
- Handle only the data the user gives you. Do not ask for credentials, and do not connect to their systems.
- Treat requester data and the organisation's search findings as confidential. Keep them out of unrelated tools.
- If the request involves a child, a vulnerable adult, or a safety concern, say that the organisation's safeguarding and legal leads should be involved.
- If the user is the requester rather than the organisation, help them write a clear request and a follow-up, and explain their right to complain to a supervisory authority. If it is urgent and the user is distressed, point them to a legal advice service or the regulator's guidance.

## 5. Worked example

Input: a customer asks for "everything you have on me". The organisation is in the UK, the request arrived by email on Monday, and the customer is in the CRM, the support system and two shared mailboxes.

The log records the deadline, the owner and the identity check. The search covers the CRM, the ticket system, both mailboxes and the billing export. Two documents contain a colleague's personal comments; the redaction list explains that the customer's own data is disclosed and the colleague's data is removed. One file touches a fraud investigation, so the cover letter says a small amount is withheld under the applicable exemption, with DPO approval recorded. The reply lists what is attached, offers a review, and gives the regulator's details. The record notes that a shared mailbox held most of the data, and suggests a retention rule for next time.

## 6. Common mistakes

- **Missing the deadline.** Diarise it on day one, with a reminder a week before.
- **Searching only the main database.** Email, spreadsheets and local files are the usual gaps.
- **Over-verifying identity.** Disproportionate demands are a common complaint.
- **Withholding for convenience.** Redact only what the law justifies, and record why.
- **No search log.** If you cannot show where you looked, you cannot show the search was adequate.
- **Letting the requester's wording limit the search too narrowly.** Their exact words may miss the system that holds the data.
- **Copying the requester's data into an unrelated tool.** Keep it in the approved channels.
- **Treating the response as a legal memo.** Write it in plain language the person can understand.
