# Review Checklist — `react-native-brownfield-migration`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** A
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/react-native-brownfield-migration --json` — `hard_failures: 0`, soft notes: R11 (shell-pattern)
- **Summary:** Official Callstack brownfield guide, but has an out-of-folder relative link and unpinned package install examples.

## Fixes applied
- Applied: Remove or replace the out-of-folder relative link ../assess-react-native-migration/SKILL.md in SKILL.md (R9).
- Applied: Require explicit user confirmation before running unpinned npx create-expo-app@latest or npm/gem install commands (R11).

See `skills/react-native-brownfield-migration/CHANGES.md` for full change log.
