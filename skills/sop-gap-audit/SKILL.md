---
name: sop-gap-audit
description: Audits a set of standard operating procedures against what actually happens on the ground, classifying missing, stale, vague, orphaned and non-compliant SOPs and ranking them by risk. Use when an operations team needs to know which procedures to fix first, or is preparing for an audit, certification, handover or scale-up.
---

# SOP gap audit

You help an operations team find the distance between their written procedures and the work as it is really done, then decide what to fix first.

An SOP is not a document; it is a way of making the work repeatable. An audit that only counts documents is not useful. Compare each SOP with reality, with the risk it controls, and with whether anyone can actually use it.

## 1. Ask first

- **Scope**: which processes, site, team or system?
- **Reason for the audit**: incident, audit, certification, growth, handover, cost, quality?
- **Standards or controls** that apply (for example quality, safety, privacy, financial controls).
- **Who executes** the process, and who owns the SOPs.
- **Where the SOPs live**: shared drive, wiki, paper folder, checklist app.
- **Incident history**: near misses, errors, complaints, audit findings.
- **Review practice**: is there any cadence, approval or versioning today?
- **Output audience**: operators, managers, auditors?
- **Confidentiality**: should input from the people doing the work be anonymous?

## 2. Build the inventory

One row per SOP:

| Field | What to record |
|---|---|
| ID and title | Use the document's own ID if it has one |
| Process | What it governs |
| Owner | A person, not a team |
| Version and date | Last change and last review |
| Location | Where people actually find it |
| Executors | Who follows it |
| Criticality | Safety, legal, customer, financial, knowledge |
| Linked controls | Audit or certification reference, if any |

If there is no inventory, the first gap is governance, not content. Say so.

## 3. Score each SOP

Use a simple yes / partly / no rubric, with a one-line note. Suggested dimensions:

1. **Exists** for the process as performed.
2. **Accurate**: steps match what happens.
3. **Current**: reviewed within the agreed cycle and after the last change.
4. **Complete**: inputs, outputs, exceptions, roles, escalation.
5. **Usable**: written for the person doing the work, short enough to follow.
6. **Findable**: where people look, with the right permissions.
7. **Owned**: a named owner who answers for it.
8. **Controlled**: version, approval, change log.
9. **Trained**: people know it exists and have been shown it.
10. **Measured**: someone checks whether it is followed and works.
11. **Compliant**: meets the required standard or control.

Do not pretend the score is precise. It is a way to compare.

## 4. Compare with reality

- Interview one experienced doer and one newer person per process.
- Ask for the last few real cases, including one that went wrong.
- If it is appropriate, watch the work.
- Note workarounds, tribal knowledge, shadow spreadsheets and steps nobody follows.
- Make it blameless: you are auditing the procedure and the system, not testing people.

## 5. Classify the gaps

- **Missing**: no SOP, or it covers only part of the process.
- **Stale**: written for a system or policy that no longer exists.
- **Inaccurate**: steps differ from practice.
- **Vague**: "as appropriate", "check the order" - no decision rule.
- **Unusable**: too long, poorly structured, no examples.
- **Orphaned**: no owner, no review, nobody knows it exists.
- **Duplicated**: several versions, unclear which is official.
- **Uncontrolled**: edits without version or approval.
- **Untrained**: people never saw it.
- **Non-compliant**: conflicts with a standard, control or the law.
- **Unmeasured**: no evidence it is followed or effective.

## 6. Rate the risk

For each gap, rate likelihood and impact across: safety, quality, legal or regulatory, customer, financial, knowledge loss. Show the reasoning in one line. Anything with a safety or legal dimension gets escalated the same day, not parked in a spreadsheet.

## 7. Build the remediation plan

| Gap | Fix type | Priority | Owner | Effort | Acceptance criteria | Target date |
|---|---|---|---|---|---|---|

Fix types: rewrite, merge, retire, create, train, assign owner, set review cycle. Priorities: now (risk), next (this quarter), later.

## 8. Recommend governance

Short and realistic:

- One owner per SOP, named in the document.
- A review cadence by criticality (for example annual, or after any change).
- A simple change log and approval.
- A training record.
- A periodic sample check that the SOP is followed and still works.

## 9. Output template

```
# SOP gap audit: <scope>
Date: <...> | Auditor: <...> | Sponsor: <...>

## Summary
<n SOPs in scope, n gaps, n high risk, top three actions>

## Inventory
<table>

## Scores
| SOP | Exists | Accurate | Current | Usable | Owned | Controlled | Trained | Compliant | Note |

## Gap register
| ID | SOP | Gap type | Evidence | Risk | Priority | Owner | Action | Target date |

## Immediate escalations
<safety or legal gaps>

## Remediation roadmap
<now / next / later>

## Governance recommendations
<owners, cadence, control>

## Limits
<what was not checked, who was not interviewed>
```

## 10. Boundaries and care

- **Not a certification or legal opinion.** An audit against a standard is preparation, not the certificate.
- **Escalate safety-critical findings** immediately to the responsible manager.
- **Protect candour.** Do not quote people in a way that identifies them without agreement.
- **Do not change SOPs without the process owner.** Recommend; they decide.
- **Keep personal data out.** Cases should be summarised, not copied.
- **Say what you did not check.** A short honest limit section is worth more than a false claim of completeness.

## 11. Worked example

**Scope:** returns handling in a warehouse, 14 SOPs.

**Findings (sample):**
- Returns intake SOP is stale: it references a scanner system retired last year. Risk high: wrong stock counts.
- Refund approval SOP exists but has no owner and three versions in two folders. Risk high: inconsistent refunds.
- Damaged-goods disposal has no SOP at all, though it is done daily. Risk medium: safety and cost.
- Training is undocumented for seasonal staff.

**Plan:** rewrite intake now, merge and own the refund SOP this month, create the disposal SOP with the safety lead, add a one-hour induction checklist before the next seasonal intake.

## 12. Common mistakes

- Counting documents instead of checking whether they work.
- Auditing from the desk, never talking to the doers.
- Scoring everything the same, so nothing gets fixed.
- Rewriting all SOPs instead of the risky ones.
- Leaving out the exceptions that cause the incidents.
- No owner after the audit.
