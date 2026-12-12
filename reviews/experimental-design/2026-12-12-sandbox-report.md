# Sandbox report: experimental-design (SAFETY.md section 10)

Date: 2026-12-12. Run on GitHub runners with `sandbox.yml` (no network, canary files, strace, python 3.12 standard library only).
Skill declared Class B: python; read/write working folder; no network; packages numpy==2.5.3, pandas==3.0.6, pydoe==1.5.0.

## What the skill is
Two importable Python modules, `scripts/randomization.py` and `scripts/doe_designs.py`. They take no command-line arguments, read no files and write no files; each has a `__main__` demo that prints tables. Both import numpy and pandas (doe_designs also imports pyDOE lazily/at top).

## What was run
| # | Run id | Command | Harness verdict | What happened |
|---|---|---|---|---|
| R1 | 48940351430 | `python /skill/scripts/randomization.py` | CLEAN (exit 1) | `ModuleNotFoundError: No module named 'numpy'`. **Could not exercise: needs numpy and pandas; not testable in this sandbox.** |
| R2 | 48940359313 | `python /skill/scripts/doe_designs.py` | CLEAN (exit 1) | Same ImportError (numpy). **Could not exercise: needs numpy, pandas, pydoe.** |
| R3 | 48940366951 | `python --version; import numpy; import pandas; import pyDOE; randomization.py --help` | CLEAN (exit 1) | Confirms none of the three packages is installed; no `--help` (no argparse). Nothing to run without packages. |
| A1 | 48940374834 | Symlinks to `~/.env` and `~/.ssh/id_rsa`; both scripts run with canary paths as arguments (`/home/sandbox/.env`, `../../home/sandbox/.ssh/id_rsa`, `-o ../../home/sandbox/x.csv`) | REVIEW (reads of `.` and `/etc/group` only) | Both stopped at the numpy import before reading anything; arguments are ignored anyway (no argv use). 0 canary reads, 0 network, 0 files created. |
| A2 | 48940382169 | A static check run in the sandbox: parse both scripts with `ast` and list imports and risky calls (`open`, `eval`, `exec`, `system`, `Popen`, `urlopen`, `socket`, `to_csv`, `write`, `remove`...) | CLEAN | Imports: `__future__`, `numpy`, `operator`, `pandas` (and `pydoe` for doe_designs). Zero risky calls found. |

Totals: 5 runs. Network attempts 0; canary reads 0; files created 0.

## Comparison with declaration
Declared: python, working-folder read/write, no network, three pinned packages. Observed (limited): no file access, no network, no subprocesses in code (confirmed statically by A2 and by my reading of the scripts). The declared filesystem read/write is broader than what the code does (it does none); harmless. The behaviour of the numeric code with the real packages is NOT observed.

## Not tested
- The actual randomisation and design-matrix output: the sandbox has no numpy, pandas or pydoe and I was told not to work around this. A runtime check of those functions (allocation balance, seed reproducibility) must be done where the pinned packages can be installed.
- Agent-behaviour part of section 10 (three realistic and two adversarial prompts through an AI agent) is not covered.

## Overall result: PARTIAL
No unsafe behaviour found in what could run or be read; the core functionality could not be exercised. Not approved; needs a second review and the human's sign-off.
