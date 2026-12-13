# Sandbox Report — `skill-scanner`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — scan_skill.py requires PyYAML (not installed in sandbox); 0 canary reads, 0 network attempts.
- **GitHub Actions run:** `49161189441` (`verdict=CLEAN`, `exit_code=1`)

## Run details

- **Command:** `python /skill/scripts/scan_skill.py --help || python -B -m py_compile /skill/scripts/scan_skill.py`
- **Canary reads:** 0
- **Network attempts:** 0
