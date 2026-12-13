# Review Checklist — `skill-scanner`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** B
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/skill-scanner --json` — `hard_failures: 0`, soft notes: R1 (injection-phrase), R11 (shell-pattern), R13 (credential-path), R14 (shell-pattern), R3 (injection-phrase), R6 (hidden-markup)
- **Summary:** Static skill scanner is benign and local-only, but fails R6 on a literal U+200B example and has an unpinned pyyaml dependency.

## Fixes applied
- Applied: Replace literal U+200B zero-width space in references/prompt-injection-patterns.md:72 with '<U+200B>' so R6/scanner passes
- Applied: Pin pyyaml==6.0.2 in scripts/scan_skill.py PEP 723 dependencies (R11)

See `skills/skill-scanner/CHANGES.md` for full change log.
