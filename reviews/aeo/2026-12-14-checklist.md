# Safety Review Checklist: aeo

- **Date:** 2026-12-14
- **Source:** `alirezarezvani/claude-skills` (`marketing-skill/skills/aeo`) @ `40b19f35dbeb989f87fae219f700cbc7af635a61`
- **License:** MIT
- **Risk Class:** B
- **Scanner:** `files=13`, `code_files=3`, `hard_failures=0`
- **Content SHA-256:** `293482101ad2082f3dc866abae888f69b97e3a3a6e617aa950dd052689a24f26`

## Fixes Applied
- R13: citation_tracker.py writes to Path.home() / '.aeo-data' (home-dir write); default to a project-local directory or require explicit --data-dir

## Verdict
Prepared for human sign-off (`awaiting-sign-off`).
