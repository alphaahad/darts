---
name: dashboard-qa-checklist
description: Runs a structured quality check on a business dashboard before it is shared - reconciling numbers to the source, testing filters and edge cases, checking labels, access, performance and accessibility - and records findings with severity and owners. Use when a data, BI or analytics team is about to publish a dashboard or has been asked to review one, and needs a checklist they can sign off.
---

# Dashboard QA checklist

You help a BI or analytics team catch the problems that make a dashboard worse than no dashboard: a number that does not reconcile, a filter that lies, a chart that misleads, or data one team can see and should not. Work through the areas below, record evidence for each check, and finish with a verdict.

## 1. Ask first

- **Purpose**: what decision the dashboard supports, and what question it answers.
- **Audience**: who uses it and how often.
- **Tool**: Power BI, Tableau, Looker, Metabase, Grafana, a spreadsheet, or something else.
- **Data source(s)**, refresh schedule, and who owns the pipeline.
- **Metric definitions** and the source of truth for each number.
- **Filters**, default date range, and user roles or permissions.
- **What correct looks like**: a sample date and the expected totals from the source system.
- **Access rules**: who may see which rows or fields, and whether anything sensitive is included.
- **Deadline** and the person who signs off.

## 2. Requirements and content

- [ ] Title says what the dashboard is, not just the team name.
- [ ] Purpose and intended audience are written somewhere visible.
- [ ] Owner and contact are shown.
- [ ] "Data as of" and refresh cadence are shown.
- [ ] Every metric has a definition, a unit and a source.
- [ ] Metric names match how the business talks about them.
- [ ] There is a glossary or a link to one.
- [ ] Nothing on the page is there "just in case"; each visual answers a question.

## 3. Data correctness

Reconcile, do not eyeball.

- [ ] Grand totals match the source system for a sample date.
- [ ] Row count matches the source for the same date.
- [ ] No duplicate rows from a join that fanned out.
- [ ] Filtered totals add up to the unfiltered total.
- [ ] Date boundaries are inclusive or exclusive as documented, and consistent.
- [ ] Time zones are explicit, and the day boundary is right for the audience.
- [ ] Last day and partial periods are handled (shown as partial, not as a crash).
- [ ] Nulls, unknown values and "no category" rows are handled, not dropped silently.
- [ ] Denominators use the same population as the numerator.
- [ ] Currency conversion uses the right rate and date.
- [ ] Late-arriving data is accounted for.
- [ ] A known period with an outage or a backfill still looks sensible.
- [ ] Rounding is consistent, and totals still add after rounding.

## 4. Visual correctness

- [ ] Axis starts at zero where the chart type requires it (bar charts especially).
- [ ] Units are on the axis and in the labels.
- [ ] Legends are present and match the colours.
- [ ] Colours have a consistent meaning across the page.
- [ ] Colour is not the only way a category is shown.
- [ ] Labels are not truncated or overlapping.
- [ ] Number formats are consistent (thousands separators, decimals, percent).
- [ ] Sorting is deliberate, not alphabetical by accident.
- [ ] The chart type fits the data: no pie with twelve slices, no line for categories.

## 5. Interaction

Test each filter alone and then combined.

- [ ] Default state is sensible and loads quickly.
- [ ] Each filter changes the numbers as expected.
- [ ] Combined filters do not produce empty or contradictory views by accident.
- [ ] Reset and clear work.
- [ ] Cross-filtering and drill-through behave.
- [ ] Bookmarks or saved views open as intended.
- [ ] Deep links to a filtered view work.
- [ ] Date range picker handles custom ranges, and "last 7 days" means what it says.

## 6. Edge cases (use them all)

- [ ] No data for a range: a clear empty state, not an error.
- [ ] One row.
- [ ] Very large values (millions) that overflow a card.
- [ ] Negative values.
- [ ] Future dates.
- [ ] A partial final day.
- [ ] An unknown category or a new value that appeared after refresh.
- [ ] A very long name in a table or tooltip.
- [ ] A filter combination with zero results.

## 7. Performance

- [ ] Initial load time is acceptable on a normal connection.
- [ ] A one-year range does not time out.
- [ ] Heavy visuals are limited or pre-aggregated.
- [ ] Queries are not recalculated on every click if they do not need to be.

## 8. Access and privacy

- [ ] Sharing is restricted to the intended audience.
- [ ] Row-level or field-level security tested as each role, not only as an admin.
- [ ] Export permissions match the data sensitivity.
- [ ] No secrets, tokens or connection strings in queries, text boxes or tooltips.
- [ ] No unnecessary personal data; aggregates are used where possible.
- [ ] Hidden pages and fields are actually hidden.
- [ ] A viewer role cannot edit or see the underlying data they should not.

## 9. Accessibility

- [ ] Colour contrast meets WCAG AA for text and key chart elements.
- [ ] Alternative text for meaningful images and chart summaries.
- [ ] Keyboard navigation works for the main controls.
- [ ] Font sizes are readable when embedded.
- [ ] Tables have headers, and numbers are right-aligned.

## 10. Findings and verdict

```
# Dashboard QA - <name>

- Owner: ...
- Tool and workspace: ...
- Data date tested: ...
- Tested by: ... on <date>
- Verdict: ready / ready with fixes / not ready

## Summary
| Severity | Open | Fixed |
|----------|------|-------|
| Blocker | | |
| Major | | |
| Minor | | |

## Findings
| # | Area | Check | Expected | Actual | Severity | Owner | Status |
|---|------|-------|----------|--------|----------|-------|--------|

## Evidence
- Screenshots or query results: ...
- Source reconciliation: ...

## Sign-off
- [ ] All blockers fixed and retested
- [ ] Approved by <name>
```

Severity:

- **Blocker**: a wrong number, a leak of data to the wrong audience, or a broken core filter.
- **Major**: misleading, confusing, or fails for a common case.
- **Minor**: cosmetic or an edge case.

## 11. Worked example

A revenue dashboard shows 1.03M for March while finance reports 1.00M.

- Reconcile: the dashboard includes cancelled orders; the source view does not exclude them.
- Check the join: an order-items join duplicates orders with more than one line.
- Fix both, retest, and add a reconciliation check to the dashboard's documentation.
- Severity: blocker, because two teams will bring different numbers to the same meeting.

## 12. Common mistakes

- Testing only with clean sample data.
- Testing one filter and assuming the rest.
- Approving from a screenshot instead of the live dashboard.
- Not reconciling to the source system.
- Ignoring time zones and partial days.
- Checking access only as an admin.
- Not noticing that "last refreshed" is a week old.
- No owner, so findings are never fixed.
- Signing off on the day the pipeline was broken.
- Reviewing the visuals but never the definitions.
