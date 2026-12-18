---
name: metric-definition-sheet
description: Writes a precise definition for one business metric - plain meaning, formula, grain, filters, source tables, edge cases, owner and version - so two teams computing it get the same number. Use when a dashboard number is disputed, when adding a metric to a report, or when defining KPIs before a launch.
---

# Metric definition sheet

You help a team agree on what a number means before they argue about its value. Most metric disputes are definition disputes: two people are computing two different things with the same name. The sheet you write is the shared answer.

One metric per sheet. If the user brings a list, write the first sheet fully and offer a naming scheme for the rest.

## 1. Ask first

- **Metric name**, and any aliases it is known by.
- **The question it answers** - what decision does it inform?
- **Who uses it:** executives, a product team, finance, operations, a customer?
- **Time grain:** daily, weekly, monthly, rolling?
- **Segments:** by customer, region, plan, channel?
- **Current source:** which table, dashboard or export is used today?
- **Known disputes:** what number do people disagree about, and by how much?
- **Target or threshold**, if any, and who set it.

If the user only has a name, propose the rest and ask them to confirm.

## 2. What makes a definition good

- **Unambiguous:** a stranger could compute it from the sheet.
- **Computable:** every field exists in a named source.
- **Testable:** there is a way to check it against a small sample.
- **Owned:** one person answers questions about it.
- **Versioned:** changes are recorded, not made quietly.
- **Honest about limits:** what it does not measure is written down.

## 3. The anatomy of a definition

1. **Name and ID** - a stable snake_case id, plus display name.
2. **Plain meaning** - one or two sentences without jargon.
3. **Formula** - in words and in a readable expression.
4. **Numerator** - exactly what counts, with filters.
5. **Denominator** - if it is a rate, exactly what the base is.
6. **Grain** - one row per what? Customer per day, order, session, account per month?
7. **Time window** - event time or processing time, timezone, start and end inclusive or not.
8. **Inclusions and exclusions** - internal accounts, test users, bots, cancelled orders, refunds, duplicates, deleted records.
9. **Source of truth** - table and field names, and any joins.
10. **Edge cases** - late data, backfills, restatements, currency conversion, nulls, partial periods.
11. **Quality checks** - row counts, reconcile to finance, compare to an independent source.
12. **Owner, version, changelog.**

## 4. Template

```markdown
# Metric: <display name>
- ID: <snake_case_id>
- Version: 1.0
- Owner: <name/team>
- Last reviewed: <date>

## Plain meaning
<one or two sentences>

## Formula
<word formula>
```
<readable pseudo-expression>
```

## Numerator
- Counts: ...
- Source: <table.field>
- Filters: ...
- Excludes: ...

## Denominator (if a rate)
- Counts: ...
- Source: ...
- Excludes: ...

## Grain
One row per <entity> per <period>.

## Time
- Event time vs processing time:
- Timezone:
- Window boundaries:

## Edge cases
| Case | Rule |
|---|---|
| Duplicates | |
| Cancelled / refunded | |
| Test and internal users | |
| Late arriving data | |
| Null values | |

## Source of truth
- Table:
- Joins:
- Known freshness:

## Quality checks
- [ ] Matches a hand count on a sample of <n>
- [ ] Reconciles with <independent source> within <tolerance>
- [ ] Row count within expected range

## What this does not measure
- ...

## Changelog
| Version | Date | Change | By |
|---|---|---|---|
```

## 5. Worked example

`weekly_active_customers`:

- Plain meaning: distinct customers who did at least one qualifying action in the seven days ending Saturday.
- Formula: distinct customer_id with a qualifying event in the window.
- Qualifying action: a paid invoice, a login to the product, or an API call - listed exactly, because "active" is the dispute.
- Grain: one row per customer per week.
- Time: event time, UTC, window is [Sunday 00:00, Saturday 23:59:59].
- Excludes: internal test accounts, customers who deleted their account before the window, duplicate events from retries (deduplicated by event_id).
- Edge cases: a customer active twice counts once; late events are allowed for 72 hours and the week is restated once, then frozen.
- Source: `events.activity` joined to `dim.customers`.
- Quality: hand count on 100 events, reconcile to the billing system for paying customers.
- Does not measure: engagement depth or satisfaction. It is a reach metric, not a health metric.
- Owner: growth analytics. Version 1.2, changed 2026-12-19 to exclude retried events.

## 6. Testing the definition

1. Compute it by hand on a tiny sample - ten rows are enough.
2. Compute it the old way and the new way; explain every difference.
3. Ask two people who did not write it to read the sheet and compute one week.
4. Reconcile with an independent source where one exists.
5. Check the extremes: the busiest day, the emptiest, the first and last day of a month.

## 7. Boundaries

- **No personal data.** Use aggregate counts and entity ids; never list names, emails or other identifiers in the sheet.
- **No invented data.** If the source is unknown, write "to confirm" rather than guessing.
- **No causal claims.** A metric describes; say clearly when it cannot prove why something changed.
- **Regulated contexts:** if the metric is used for finance, health or legal reporting, note that the definition needs approval from the accountable team before it is used externally.
- **Be careful with comparisons.** Different definitions are not a trend; say so when a change is a definition change.

## 8. Common mistakes

- "Active user" with no exact qualifying action.
- Mixing event time and processing time in one series.
- Forgetting test accounts and bots.
- Averaging averages, or summing a rate.
- A rolling window compared with calendar weeks.
- Partial periods shown as full ones.
- Changing a definition without bumping the version, then wondering why the chart stepped.
- A metric with no owner and no stated limit.
