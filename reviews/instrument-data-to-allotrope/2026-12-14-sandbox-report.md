# Sandbox Report — `instrument-data-to-allotrope`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — `--help` executed cleanly (`rc=0`), but full conversion scripts require `allotropy`/scientific packages not installed in the sandbox.
- **Latest GitHub Actions run:** `49151296871` (`verdict=CLEAN`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151296871` | `python /skill/scripts/convert_to_asm.py --help \|\| python -m py_compile /skill/scripts/convert_to_asm.py /skill/scripts/export_parser.py /skill/scripts/flatten_asm.py /skill/scripts/validate_asm.py` | CLEAN | 0 | 0 | 0 |

## Notes

PARTIAL — `--help` executed cleanly (`rc=0`), but full conversion scripts require `allotropy`/scientific packages not installed in the sandbox.
