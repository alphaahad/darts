# Review Checklist — `upgrading-dbt`

- **Date:** 2026-12-14
- **Reviewer (first pass):** AI first pass
- **Risk class:** C
- **Verdict:** ready (`awaiting-sign-off`, modified)
- **Scanner:** `python -I scripts/scan_skill.py skills/upgrading-dbt --json` — `hard_failures: 0`, soft notes: R11 (shell-pattern), R13 (credential-path)
- **Summary:** Official dbt Labs upgrade skill downloads/runs unpinned git+https package and unpinned pip installs at runtime in scripts/tools.py (R11).

## Fixes applied
- Applied: Pin MIGRATE_1X_SPEC in scripts/tools.py:87 to an exact commit SHA instead of unpinned git+https://... (R11)
- Applied: Pin dbt-core and adapter packages in scripts/tools.py:_resolve_dbt or require pre-installed DBT_TARGET_BIN / --no-build (R11)
- Applied: Pin pyyaml version in SKILL.md / scripts/tools.py usage instructions (R11)

See `skills/upgrading-dbt/CHANGES.md` for full change log.
