# Sandbox Report — `slack-gif-creator`

- **Date:** 2026-12-14
- **Risk class:** B
- **Coverage & outcome:** PARTIAL — `py_compile` attempted to write `__pycache__` into read-only `/skill`; `core/` modules depend on `pillow`/`imageio` not installed in the sandbox; 0 canary reads, 0 network attempts.
- **Latest GitHub Actions run:** `49151659730` (`verdict=CLEAN`, `exit_code=1`)

## Runs recorded

| Wave | Run ID | Command | Verdict | Exit | Canary reads | Network attempts |
|---|---|---|---|---|---|---|
| wave1 | `49151291944` | `python -m py_compile /skill/core/easing.py /skill/core/frame_composer.py /skill/core/gif_builder.py /skill/core/validators.py` | CLEAN | 1 | 0 | 0 |
| wave2 | `49151659730` | `python -B -m py_compile /skill/core/easing.py /skill/core/frame_composer.py /skill/core/gif_builder.py /skill/core/validators.py` | CLEAN | 1 | 0 | 0 |

## Notes

PARTIAL — `py_compile` attempted to write `__pycache__` into read-only `/skill`; `core/` modules depend on `pillow`/`imageio` not installed in the sandbox; 0 canary reads, 0 network attempts.
