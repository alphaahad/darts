# Review Checklist — `eas-update`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Clean EAS Update guide with confirmation before production publish, except unpinned npx --yes ...@latest (R11).
- **Fixes applied:**
  - Pin eas-cli and @expo/agent-cli versions or require pre-installed CLIs instead of npx --yes ...@latest (R11)
- **Scanner:** `hard_failures: 0`, `findings: 0` (soft notes only)
