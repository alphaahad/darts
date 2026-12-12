# Tone Matching

> Modified by Skilling, 2026-12-12: payment history comes from the connected ledger (not only QuickBooks); subject lines use a currency code instead of `$`; the occasionally-late band is more than 25% and up to 50%. Original: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/small-business/skills/invoice-chase/reference/tone-matching.md

Scoring logic and email tone guidelines for invoice-chase.

## Scoring

Score each customer using the connected ledger's payment history for the last 12 months. Require a minimum of 3 invoices to score; fewer than 3 defaults to `occasionally-late`.

| Score | Criteria |
|---|---|
| `good-payer` | Paid on time or early in ≥ 75% of invoices |
| `occasionally-late` | Paid late in more than 25% and up to 50% of invoices, or fewer than 3 invoices on record |
| `repeat-late` | Paid late in > 50% of invoices |

"On time" means payment received on or before the invoice due date.

## Tone by score

| Score | Tone | Character |
|---|---|---|
| `good-payer` | Gentle | Friendly, assumes oversight. Opens with grace. |
| `occasionally-late` | Neutral | Professional, no judgment. Factual follow-up. |
| `repeat-late` | Firm | Direct, states a deadline. No warmth, no accusation. |

## Subject lines

- Gentle: `Quick reminder: Invoice #[N] for [currency code] [amount]`
- Neutral: `Following up: Invoice #[N] — [currency code] [amount] past due`
- Firm: `Past due notice: Invoice #[N] — [currency code] [amount] ([X] days overdue)`

## Body structure (all tones)

Every reminder includes: invoice number(s), total amount due, original due date, days overdue, and payment link or instructions.

Tone-specific additions:
- **Gentle**: one acknowledgment sentence ("I know things get busy")
- **Neutral**: none — facts only
- **Firm**: one deadline sentence ("Please remit by [date]")

One call to action per email. Never two.

## Consolidation rule

If a customer has multiple overdue invoices, combine into one email. List each invoice (number, amount, due date), then state the combined total. Use the customer's score, not the most overdue invoice's score.
