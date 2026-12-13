# Review Checklist — `expo-upgrade`

- **Date:** 2026-12-14
- **Reviewer (first pass):** Gemini (AI first pass)
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`)
- **Summary:** Expo SDK upgrade guide uses unpinned npx --yes @expo/agent-cli@latest / expo-codemod (R11) and rm -rf without confirmation (R16). Fixes applied: Pin @expo/agent-cli and expo-codemod versions or require pre-installed CLIs (R11); Require explicit user confirmation before running rm -rf node_modules .expo (R16). Post-fix scan: 0 hard failures, 4 soft/informational findings.
