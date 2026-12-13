# Review Checklist — `stripe-directory`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Well-hardened Stripe Directory lookup skill, but includes a `curl | sh` CLI install command (R11). Fixes applied: In SKILL.md (CLI setup section), replace `curl -fsSL https://cli.stripe.com/install.sh | sh` with a link to https://docs.stripe.com/cli/install or package-manager install instructions (R11).. Post-fix scan: 0 hard failures, 3 soft/informational findings.
