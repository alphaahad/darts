# Review Checklist — `expo-web-to-native`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Web-to-native migration guide uses unpinned npx --yes @expo/agent-cli@latest and unpinned npm i -g installs (R11). Fixes applied: Pin @expo/agent-cli, agent-browser, and @swmansion/argent versions or require pre-installed CLIs instead of @latest / unpinned npm i -g (R11). Post-fix scan: 0 hard failures, 3 soft/informational findings.
