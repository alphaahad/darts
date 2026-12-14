# Changes for `decision-logger`

Modified for Skilling on 2026-12-14:

- Change ~/.claude/decisions/ paths to a project-local or user-specified path (avoid ~/.claude/ home-dir/agent-config writes per R13/R14) and add path confinement check to --file in scripts/decision_tracker.py.
