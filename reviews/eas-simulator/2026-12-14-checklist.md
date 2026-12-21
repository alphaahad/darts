# Review Checklist — `eas-simulator`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Strong security hygiene around tokens and public links, but uses unpinned npx --yes ...@latest and unpinned npm install -g @swmansion/argent (R11).
- **Fixes applied:**
  - Pin eas-cli, agent-device, @expo/agent-cli, and @swmansion/argent versions or require pre-installed CLIs instead of @latest/unpinned npm install -g (R11)
- **Scanner:** `hard_failures: 0`, `findings: 23` (soft notes only)

## Re-grade, 2026-12-21

Re-graded to **Class C** under the 2026-12-21 rule (the agent changes remote state, publishes, or acts with the user's login/credentials through its own tools). Set to `awaiting-sign-off`: Class C needs a sandbox report with network monitoring and a second review before approval.
