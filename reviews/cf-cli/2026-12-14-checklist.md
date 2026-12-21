# Review Checklist — `cf-cli`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Cloudflare cf CLI guide has unpinned global npm install (R11) and suggests editing user-level AGENTS.md/CLAUDE.md without confirmation (R14). Fixes applied: Pin cf package version in npm install --global cf (R11); Require explicit user confirmation before adding instructions to user-level AGENTS.md or CLAUDE.md (R14). Post-fix scan: 0 hard failures, 6 soft/informational findings.

## Re-grade, 2026-12-21

Re-graded to **Class C** under the 2026-12-21 rule (the agent changes remote state, publishes, or acts with the user's login/credentials through its own tools). Set to `awaiting-sign-off`: Class C needs a sandbox report with network monitoring and a second review before approval.
