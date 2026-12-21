# Changes

## 2026-12-21

- **SKILL.md** - removed the `customer { defaultEmailAddress { emailAddress } }` field from
  the `abandonedCheckouts` query, reworded best practice 5 so it works from the aggregated
  cart-value tiers instead of customer emails, and added a modification notice at the top
  of the file.
  Why: SAFETY.md checklist F (no collection of personal data beyond what the task strictly
  needs) - the report only aggregates counts by cart value and hour, so the email address
  was never used.

The original skill is MIT-licensed; these changes are offered under the same licence.
Original: https://github.com/40rty-ai/shopify-admin-skills/tree/3862ed1e7b026c3a9d018bbfc34cac361f077782/skills/conversion-optimization/shopify-admin-checkout-abandonment-report
