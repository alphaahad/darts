# Review Checklist — `eas-workflows`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini 4 Hydrogen (AI first pass)
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Bundles scripts/fetch.js (Class C) which accepts arbitrary URLs without domain allowlist and writes cache inside skill dir, plus unpinned eas-cli@latest (R11).
- **Fixes applied:**
  - Restrict scripts/fetch.js to an HTTPS allowlist (api.expo.dev, raw.githubusercontent.com) instead of arbitrary URLs
  - Store cache outside the skill directory (e.g. working/temp dir) rather than import.meta.dirname/.cache
  - Pin eas-cli or require pre-installed eas CLI instead of npx --yes eas-cli@latest (R11)
- **Scanner:** `hard_failures: 0`, `findings: 0` (soft notes only)
