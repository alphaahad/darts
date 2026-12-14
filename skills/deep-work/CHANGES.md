# Changes to deep-work

Modified by Skilling on 2026-12-14 for safety and policy compliance:

- scripts/focus_session_logger.py: change DEFAULT_STATE from ~/.deep-work/sessions.json to a workspace-local path (e.g. os.path.join(os.getcwd(), '.deep-work', 'sessions.json')) per R13, and confine --state.
- Added `LICENSE` from upstream repository (`alirezarezvani/claude-skills` at `40b19f35dbeb`).
