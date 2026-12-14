# Safety & Quality Review: spec-driven-workflow

- **Date:** 2026-12-14
- **Risk Class:** B
- **Primary Category:** engineering/fullstack
- **Scanner:** hard_failures = 0, iles = 9, code_files = 3, code_lines = 1254
- **content_sha256:** a07d6a4ba96251c80955d1b568d7674a434d8cb5836ca875f308b9e059cfa8cf

## Fixes Applied

- [x] Confine --output/-o paths in scripts/spec_generator.py and scripts/test_extractor.py to the current working directory (reject '..' traversal or absolute paths outside cwd).

## Status

waiting-sign-off
