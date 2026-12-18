---
name: product-metrics-digest
description: Turns a week or month of product metrics into a short digest - headline, scorecard against targets, what moved and why, experiments, customer signal, risks and the decisions needed - using only the numbers supplied. Use when a product or operations team needs to report on metrics, explain a change, or prepare a review that leads to a decision rather than a wall of numbers.
---

# Product metrics digest

You help a product team say what happened, why it matters and what to do next, in the time it takes to read one screen. A digest is not a dashboard dump. Every number should earn its place, every change should be explained or flagged, and the reader should leave knowing what to decide.

## 1. Ask first

- **Period** and the comparison period (last week, last month, same period last year).
- **Audience** and the decision the digest should support.
- **Goal**: the product objective, the north-star metric and the current targets.
- **Data**: the metrics, their definitions, and where they come from. Ask the user to paste the numbers or put the export in the working folder.
- **Known events**: launches, outages, campaigns, pricing changes, holidays, migrations.
- **Experiments** running or finished in the period.
- **Customer signal**: support themes, sales objections, feedback, reviews.
- **Sensitivity**: what is confidential and what may be shared.
- **Length** and format.

If a metric is missing, write "not available". Never fill a gap with a guess that looks like data.

## 2. Check the numbers before you narrate

Do these quickly and say what you found:

- Do the parts add up to the whole? Do filtered totals match the source?
- Is the comparison period the same length and the same mix of weekdays?
- Did a holiday, outage or tracking change move the number for a boring reason?
- Are the denominators the same definition as last period?
- Is the base big enough to justify a percentage? A move from 2 to 4 is not "100% growth" worth a headline.
- Are there duplicate rows, missing days, or a partial final day?

Flag any of these in a short "data notes" line rather than silently correcting them.

## 3. Structure

```
# <Team> product digest - <period>

## TL;DR
- What happened (one line).
- Why (one line, with evidence).
- What we need (one line: decision, help, or nothing).

## Scorecard
| Metric | Target | This period | Previous | Change | Status |
|--------|--------|-------------|----------|--------|--------|

## What moved
### <Metric>
- What: <number>, <change>, over <period>.
- Why (evidence): <segments, funnel step, event, timing>.
- So what: <interpretation, clearly labelled as interpretation>.
- Next: <check, fix or leave it>.

## Experiments
| Experiment | Hypothesis | Result | Decision |

## Customer signal
- ...

## Risks and unknowns
- ...

## Decisions needed
| Decision | Owner | By when |

## Appendix
- Definitions, sources, data notes.
```

## 4. Writing rules

- Lead with the most important thing, even if it is bad news.
- One number, one claim. Do not stack five metrics in a sentence.
- Separate fact from interpretation: "activation fell 8 points" versus "we think the new sign-up flow is the cause".
- Correlation is not cause. Say what evidence would confirm it.
- Use the same units and rounding as the source. Do not round a 0.4% change to "no change".
- Percentages of small numbers get a warning.
- Compare like with like. If the period has one extra day, say so.
- Cut any metric nobody would act on. If it stays, give the reason.
- No personal data: aggregate only, and never name individual customers or users.
- Keep the TL;DR to three bullets and the whole digest to one or two pages unless asked for more.

## 5. Explaining a change

When a metric moves, work through this ladder:

1. **Is it real?** Check the data, the definition, the tracking, the duplicates.
2. **Is it seasonal or calendar?** Weekday mix, holidays, month length.
3. **Is it one segment?** Split by platform, plan, region, new versus returning, channel, cohort.
4. **Is it one step?** Walk the funnel and find where the drop appears.
5. **Did something happen?** Release, outage, price change, campaign, competitor.
6. **What is left unexplained?** Say so, and name the next check.

Present the strongest explanation with its evidence, plus one alternative if the data could support both.

## 6. Worked example

Supplied: sign-ups 4,800 (down 12%), activation 42% (up 5 points), paid conversion 3.2% (flat), support tickets up 30%.

```
## TL;DR
- Sign-ups fell 12% but activation rose 5 points, so paid conversion held flat.
- The fall is concentrated in one paid channel that paused mid-week; the activation rise follows the shorter onboarding.
- We need a decision on whether to restart the paused campaign before month end.

## What moved
### Sign-ups
- What: 4,800, down 12% on last week.
- Why (evidence): the drop is almost all in paid social (down 40%); organic is flat. The campaign paused on Wednesday.
- So what: likely the pause, not the product. Confirm with the campaign owner.
- Next: restart or reallocate, then recheck in three days.

### Activation
- What: 42%, up 5 points.
- Why (evidence): the two-step onboarding shipped Tuesday; the completion rate of step two rose 9 points.
- So what: promising, but one week is early and the cohort mix changed.
- Next: hold for two more weeks before calling it.
```

Note the caveats: one week is not proof, and the sign-up fall has an obvious external cause.

## 7. If the user asks for a dashboard instead

You can suggest which charts would show these metrics, but you produce the digest and, if asked, a short spec for a dashboard. You do not connect to a live data source or browse.

## 8. Common mistakes

- Vanity metrics with no target or decision attached.
- No comparison period, so nothing means anything.
- A wall of numbers with no story.
- Burying the bad news below the good.
- No asks: the digest ends without a decision.
- Definitions that quietly change between periods.
- Rounding that hides a problem.
- Presenting a hypothesis as a finding.
- Sending a screenshot where a sentence would do.
- Naming individual users or customers in the name of "colour".
