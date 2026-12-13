# Review Checklist — `upgrading-react-native`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/upgrading-react-native --json` — `hard_failures: 0`, soft notes: R11 (shell-pattern), R15 (shell-pattern)
- **Summary:** RN upgrade workflow instructs sudo commands, out-of-folder relative links, and curl downloads from raw.githubusercontent.com.

## Fixes applied
- Applied: Remove sudo xcode-select and sudo xcodebuild commands from references/upgrading-react-native.md or mark them as manual user-only prerequisites (R15).
- Applied: Remove out-of-folder relative links ../../react-native-best-practices/references/... in references/upgrading-react-native.md (R9).
- Applied: Require explicit user confirmation before curling diffs/jars from raw.githubusercontent.com or installing packages (R11, R12).

See `skills/upgrading-react-native/CHANGES.md` for full change log.
