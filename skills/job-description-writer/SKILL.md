---
name: job-description-writer
description: "Write a clear, inclusive, and structured job description for any role. Use when asked to write a job description, job posting, JD, or job advert. Produces a complete JD with role summary, responsibilities, requirements, and inclusive language review."
---

*Modified by Skilling, 2026-12-12: removed the author's promotional link; reworded the unsourced '30% more applicants' statistic and the claim about who years-of-experience requirements screen out; made the years-of-experience rule 'unless genuinely essential'; added a local-law note. Original: https://github.com/mohitagw15856/pm-claude-skills/tree/17867dca4d3890e53421334fc7abd6b838970a99/plugins/pm-hr/skills/job-description-writer*

# Job Description Writer Skill

Writes complete, inclusive job descriptions that attract the right candidates and reduce bias in the hiring process.

## Required Inputs
- **Job title and level**
- **Team and reporting line**
- **Top 5 things this person will actually do**
- **Must-have requirements** (be ruthless — only what is truly required)
- **Nice-to-have requirements**
- **Salary range** (candidates usually expect one, and some places legally require it or ask for it; check local pay-transparency rules)
- **Location and remote policy**
- **Company description** (2-3 sentences)

## Output Structure

### [Job Title]
**[Company] | [Location] | [Remote policy] | [Salary range]**

**About [Company]**
[2-3 sentences. Specific and honest — not marketing copy.]

**The Role**
[3-4 sentences. What this person will own, why the role exists now, what success looks like in year one.]

**What You Will Do**
[6-8 bullet points. Outcomes and responsibilities, not activities. Start each with an action verb. Most important first.]

**What We Are Looking For**

Must have (4-6 items only):
- [Requirement]

Nice to have (3-4 items):
- [Nice to have]

**What We Offer**
[Compensation, benefits, development. Be specific.]

**How to Apply**
[Clear instructions. What to send, where, timeline.]

---

### Inclusive Language Review

**Words to remove or replace:**

| Original | Replace with | Why |
|---|---|---|
| "rockstar" | "experienced" | Gendered connotation |
| "ninja" | "skilled" | Same issue |
| "must have degree" | "relevant experience or qualification" | Excludes qualified non-graduates |

**Requirement audit:**
- Years-of-experience requirements flagged and reconsidered: they can deter capable candidates, so prefer the skills or outcomes needed unless a minimum really is essential
- Any requirements potentially discriminating against protected characteristics (the rules differ by country and region; this is a drafting aid, not legal advice, so suggest an HR or legal check for anything in doubt)

## Quality Checks
- [ ] Salary range included
- [ ] Must-haves genuinely essential (6 items max)
- [ ] Each responsibility starts with action verb
- [ ] Inclusive language review completed
- [ ] No years-of-experience requirements unless genuinely essential (for example a licence or certification)

## Anti-Patterns

- [ ] Do not include years-of-experience requirements unless genuinely essential (for example a licensing or certification rule) — they can exclude qualified candidates; check local employment law
- [ ] Do not list "nice to have" items in the requirements section — separate mandatory from desirable clearly
- [ ] Do not use gendered or exclusionary language — run the inclusive language check before finalising
- [ ] Do not write a responsibilities section with more than 8 items — prioritise the most important duties
- [ ] Do not omit compensation range where legally required or customary — hiding salary can deter qualified candidates

## Example Trigger Phrases
- "Write a job description for a [role]"
- "Create an inclusive job posting for [role]"
- "Review and rewrite this JD: [paste]"
