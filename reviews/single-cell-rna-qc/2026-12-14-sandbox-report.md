# Sandbox Report — `single-cell-rna-qc`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — `qc_analysis.py` requires `anndata` (`No module named 'anndata'`), not installed in the sandbox.
- **Latest GitHub Actions run:** `49151307405` (`verdict=CLEAN`, `exit_code=1`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151307405` | `python /skill/scripts/qc_analysis.py --help \|\| python -m py_compile /skill/scripts/qc_analysis.py /skill/scripts/qc_core.py /skill/scripts/qc_plotting.py` | CLEAN | 1 | 0 | 0 |

## Notes

PARTIAL — `qc_analysis.py` requires `anndata` (`No module named 'anndata'`), not installed in the sandbox.
