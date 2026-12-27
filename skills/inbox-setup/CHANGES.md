# Changes to inbox-setup

Modified by Skilling on 2026-12-14 for safety and policy compliance:

- scripts/section_progress_tracker.py: change SESSIONS_DIR from Path.home() / '.inbox_setup_sessions' to a workspace-local or explicit --sessions-dir path (R13) and validate session name against path traversal.
- Added `LICENSE` from upstream repository (`alirezarezvani/claude-skills` at `40b19f35dbeb`).

- 2026-12-28 (`references/grill_me_section_walk.md`): Converted dangling out-of-folder relative markdown links to plain text — SAFETY.md R9
