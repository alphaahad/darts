# Sandbox Report — `scvi-tools`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — `--help` executed cleanly (`rc=0`), but `scvi`/`anndata`/`torch` are not installed in the sandbox.
- **Latest GitHub Actions run:** `49151302107` (`verdict=CLEAN`, `exit_code=0`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151302107` | `python /skill/scripts/validate_adata.py --help \|\| python -m py_compile /skill/scripts/validate_adata.py /skill/scripts/prepare_data.py /skill/scripts/train_model.py` | CLEAN | 0 | 0 | 0 |

## Notes

PARTIAL — `--help` executed cleanly (`rc=0`), but `scvi`/`anndata`/`torch` are not installed in the sandbox.
