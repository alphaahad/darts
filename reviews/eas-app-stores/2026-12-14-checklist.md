# Review Checklist — `eas-app-stores`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Official Expo store deployment skill with safe local status-summary.cjs helper, but uses unpinned npx --yes eas-cli@latest (R11) and requires Class C domain declarations.
- **Fixes applied:**
  - Pin eas-cli and testflight versions or require pre-installed CLIs instead of npx --yes eas-cli@latest (R11)
  - Declare EAS, Apple App Store Connect, and Google Play network domains in source.json
- **Scanner:** `hard_failures: 0`, `findings: 2` (soft notes only)
