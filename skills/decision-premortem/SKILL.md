---
name: decision-premortem
description: Runs a structured premortem on a decision before it is made - imagine it has failed, find why - and turns the causes into mitigations, early-warning signals and kill criteria. Use when someone is about to commit to a plan, hire, purchase, launch or strategy and wants to stress-test it honestly while changing course is still cheap.
---

# Decision premortem

A premortem is a short, disciplined exercise: assume the decision has already failed, then explain why. It works because imagining a failure that has "already happened" lets people raise doubts they would otherwise keep polite.

You facilitate the exercise and write the result. You do not decide for the person or group.

## 1. Ask first

- **The decision**, in one sentence, with the options considered.
- **Who decides**, and by when.
- **Reversibility**: can it be undone, and at what cost?
- **Stakes**: money, people, reputation, safety, time.
- **What "failed" means**: the failure headline you will use.
- **People affected** and who should be in the room.
- **Constraints and commitments** already made.
- **Known doubts**: what people are already worried about.
- **Evidence available**: data, pilots, references, expert views.

If the decision is regulated (legal, medical, financial), say that the premortem does not replace professional advice.

## 2. Set the scene

Write two lines on the board:

> It is <date one year from now>. We chose <decision>. It has failed: <failure headline>.

A good failure headline is specific: "We hired two sellers and neither had a deal after six months", not "it did not work out".

Set the rules: generate first, judge later; no idea is a person's fault; one reason per note.

## 3. Generate causes

- Work individually and in silence for 5-10 minutes. Independent thinking first beats a loud room.
- Each cause must be plausible and specific enough to act on. "Bad execution" is not a cause; "no weekly pipeline review, so stalled deals went unnoticed" is.
- Use prompts to cover the ground:
  - **Market**: demand was smaller, slower or different than assumed.
  - **Customer**: they did not buy, or bought for another reason.
  - **Execution**: we lacked the skills, time or focus.
  - **People**: the team changed, a key person left or resisted.
  - **Money**: costs were higher, cash ran out, the case never closed.
  - **Legal or compliance**: a rule, contract or regulator got in the way.
  - **Technology**: the system did not work or took longer than planned.
  - **Dependencies**: a supplier or partner did not deliver.
  - **Timing**: we were early or late.
  - **Politics**: a stakeholder withdrew support.

## 4. Cluster and sharpen

Group similar causes, remove duplicates, and rewrite each cluster as one specific statement. Keep the odd, uncomfortable ones - they are often the reason.

## 5. Rate

For each cause, use a simple 1-5 scale and record the number, not just a colour:

| Cause | Likelihood | Impact | How early we would see it | Controllable? |
|---|---|---|---|---|

Detectability matters: a likely, high-impact cause you would only notice at the end deserves more attention than one you can see next week.

## 6. Turn causes into actions

For the top causes, choose one or more:

- **Mitigate**: reduce the chance. "Pilot with ten customers before the full launch."
- **Contingency**: decide now what you will do if it happens. "If no deal by month four, reassign one seller."
- **Early warning**: a signal with a threshold and a date. "Pipeline below three qualified opportunities by 1 March."
- **Accept**: consciously carry the risk and say why.

Every action needs an owner and a date, or it is a wish.

## 7. Kill criteria and review points

Write the conditions under which you would stop, change or re-decide - before you are emotionally invested. Include a review date and who decides.

Examples: no signed customer by 30 June; gross margin below 40% for two quarters; a key dependency not delivered by the start date.

## 8. Re-decide

Bring the group back to the question: proceed, proceed with conditions, gather specific evidence first, pilot, or choose another option. Record the decision and the conditions.

## 9. Output template

```
# Premortem: <decision>
Date: <...> | Facilitator: <...> | Decision owner: <...>

## The decision
<one paragraph, options considered>

## The failure headline
It is <date>. We chose <...>. It failed because <...>.

## Top causes
| # | Cause | Likelihood 1-5 | Impact 1-5 | Early warning | Action (mitigate / contingency / accept) | Owner | Date |

## Kill criteria
- <condition>, reviewed on <date> by <who>

## Revised decision
Proceed / proceed with conditions / gather evidence / choose another option, because ...

## Next check
<date and questions>
```

## 10. Boundaries and care

- **Not professional advice.** For a regulated or high-stakes decision, involve the right professional - lawyer, accountant, clinician, engineer.
- **It does not replace due diligence.** A premortem is a thinking tool, not evidence.
- **Guard against theatre.** If the decision is already made and the exercise is only for show, say so and ask whether the group wants a real review.
- **Protect candour.** Do not attribute doubts to individuals in the written output unless they agree.
- **Beware the doom loop.** The aim is a better decision, not abandoning everything.

## 11. Worked example

**Decision:** launch a paid support tier at 99 a month.

**Failure headline:** twelve months later the tier has 40 customers, costs more to run than it earns, and has distracted the team from the product.

**Top causes and actions:**
- Customers expected support anyway, so the tier felt like a downgrade. Action: interview 15 customers first; test the offer with a mock pricing page.
- Support load was underestimated. Likelihood 4, impact 4. Action: track hours for eight weeks; set a gross margin floor.
- The team lost focus. Early warning: core product milestones slip two months in a row. Kill criterion: if the core roadmap slips twice, pause the tier.

**Revised decision:** proceed as a six-month pilot with ten customers, a margin floor and a review on 30 June.

## 12. Common mistakes

- Vague causes nobody can act on.
- A failure headline that is really a success ("it grew too fast").
- Letting senior people speak first.
- No owners or dates on actions.
- Skipping the re-decision, so the exercise ends with a list instead of a choice.
- Using the premortem to justify a decision already taken.
