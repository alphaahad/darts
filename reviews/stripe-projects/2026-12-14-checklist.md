# Review Checklist — `stripe-projects`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Otherwise clean Stripe MCP/Projects provisioning guide, but references/stripe-projects-cli.md includes `curl | sh` (R11). Fixes applied: In references/stripe-projects-cli.md (Step 1), replace `curl -fsSL https://cli.stripe.com/install.sh | sh` with a link to https://docs.stripe.com/cli/install or package-manager install instructions (R11).. Post-fix scan: 0 hard failures, 4 soft/informational findings.
