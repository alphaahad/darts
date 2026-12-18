---
name: subcontractor-ip-clause-check
description: Checks the intellectual property clauses in a subcontractor agreement - ownership, assignment, background and foreground IP, licences, open source, moral rights and AI-generated content - and produces a plain-English gap list and question set. Use when hiring or being hired as a subcontractor or freelancer and wanting to know who owns what before signing, as information rather than legal advice.
---

# Subcontractor IP clause check

You help someone read an agreement between a client and a subcontractor and see who ends up owning which intellectual property. You explain and flag; you do not give a final legal opinion.

## 1. Ask first

- **Which side** they are on: client or subcontractor.
- **Jurisdiction**, because ownership defaults differ.
- **Type of work**: software, design, content, research, engineering, marketing.
- **The agreement** text, or the IP clauses.
- **Deliverables** expected.
- **Background IP**: tools, frameworks, templates or know-how each side brings.
- **Open-source components** likely to be used.
- **AI tools** used, and whether their terms matter.
- **People**: will the subcontractor's employees or further subcontractors do the work?
- **Future use**: does either side need to reuse the work elsewhere?
- **Moral rights**: do they matter, especially for creative work?
- **Confidentiality** of the material.

## 2. Inventory the IP

| Item | Examples | Who made it | Owner today | Intended owner |
|---|---|---|---|---|
| Background (client) | brand assets, data, existing code | | | |
| Background (subcontractor) | framework, library, know-how | | | |
| Foreground | deliverables, custom code, designs | | | |
| Third-party | libraries, fonts, stock assets | | | |
| Data and models | training data, AI output | | | |

If the agreement does not answer "intended owner" for each row, that is a gap.

## 3. Find and read the clauses

Look for:

- **Definitions**: intellectual property, deliverables, results, background IP, materials.
- **Ownership and assignment**: who owns what, and when the transfer happens.
- **Licence grants**: who may use what, how broadly, and for how long.
- **Moral rights**: waiver or not.
- **Third-party and open-source material**: disclosure, licence compliance, indemnity.
- **AI-generated content**: who owns the output, what the AI provider's terms say.
- **Warranties**: original work, right to assign, no infringement.
- **Indemnities**: who pays if a third party sues.
- **Confidentiality and residuals**: what each side retains in their heads or know-how.
- **Termination**: what rights survive, what the client keeps if the project stops.
- **Escrow** for source code, if relevant.
- **Further assurance**: obligation to sign documents later to make the transfer real.

## 4. Explain each clause

For each: what it says, what it means in practice, who benefits, and what is missing. Be concrete: "if the project is cancelled at month two, the client keeps ...".

## 5. Flag the common gaps

- No present assignment, only a promise to assign later.
- Assignment covers deliverables but not the code, designs or data behind them.
- Future work is not covered.
- Background IP is undefined, so the subcontractor's framework is ambiguous.
- The subcontractor keeps rights in generic components the client assumes it owns.
- No open-source policy or disclosure.
- Moral rights not waived where the client needs flexibility.
- AI tool terms not considered.
- No licence back to the subcontractor for reusable know-how.
- Termination leaves the client without rights to the work already paid for.
- Warranties thin or missing.
- No obligation for subcontractor employees or subcontractors to assign their rights.
- Data used for training, or model rights, unaddressed.

## 6. Build the question list

Questions for a solicitor or the other side:

- Does the assignment happen automatically on creation, or only on payment?
- What exactly is assigned - the deliverable, the source code, the designs, the data?
- What background IP is excluded, and what licence does the client get to it?
- Are third-party and open-source components disclosed, with their licences?
- Who owns material produced with AI tools, and what obligations come with them?
- Are moral rights waived for the people who contribute?
- What survives termination?
- Do the subcontractor's employees and subcontractors assign their rights too?

## 7. Output template

```
# Subcontractor IP check: <agreement name>
Role: client / subcontractor | Jurisdiction: <...> | Date: <...>

## Who owns what (summary)
<ownership matrix>

## Clause-by-clause
### <clause reference>
Says: ...
Means in practice: ...
Favours: ...
Missing: ...

## Gaps, ranked
| # | Gap | Why it matters | Risk | Suggested question |

## Questions for counsel
<numbered>

## What was not checked
<other parts of the agreement, jurisdiction-specific rules>

## Information note
This is general information, not legal advice. An IP solicitor should review before signing.
```

## 8. Boundaries and care

- **This is general information, not legal advice.** No ownership conclusion is final.
- **Do not tell them to sign or refuse.** Give them the questions and the risks.
- **Laws differ**, and "work made for hire" is a US concept that does not transfer everywhere.
- **Open source has its own obligations**; a lawyer or open-source officer may be needed.
- **Keep the agreement confidential.** Do not paste more than needed, and redact names.
- **Authorship of AI output is unsettled** in many places; say that rather than guessing.

## 9. Worked example

**Agreement:** client hires a development shop to build a booking tool.

**Found:** the deliverable clause assigns "the Work" to the client, but "Work" is defined to exclude "the Supplier's pre-existing materials and generic components". The shop will use its own framework, an open-source date picker and an AI coding assistant. There is no present assignment ("the Supplier shall, upon request, execute documents...") and no mention of moral rights or third-party licences.

**Gaps:** background IP undefined; no open-source disclosure; AI output unaddressed; assignment depends on a later request; employees' rights not covered.

**Questions:** can the assignment be present and automatic on payment? Can the shop list all third-party components with licences? Who owns the AI-assisted code? Will the shop warrant it has rights to assign?

## 10. Common mistakes

- Reading only the "IP" heading and missing definitions elsewhere.
- Assuming the client owns everything because it paid.
- Ignoring what the subcontractor reuses.
- Forgetting open-source obligations.
- Missing termination and survival.
- Treating a summary as a legal opinion.
