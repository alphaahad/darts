# Review Checklist — `eas-hosting`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Clean Expo EAS Hosting guide except for unpinned npx --yes eas-cli@latest runtime execution (R11).
- **Fixes applied:**
  - Pin eas-cli version or require pre-installed eas CLI instead of npx --yes eas-cli@latest (R11)
  - Require explicit user confirmation before deploy --prod or env:create
- **Scanner:** `hard_failures: 0`, `findings: 1` (soft notes only)

## Re-grade, 2026-12-21

Re-graded to **Class C** under the 2026-12-21 rule (the agent changes remote state, publishes, or acts with the user's login/credentials through its own tools). Set to `awaiting-sign-off`: Class C needs a sandbox report with network monitoring and a second review before approval.
