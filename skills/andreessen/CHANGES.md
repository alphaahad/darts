# Changes to andreessen

Modified by Skilling on 2026-12-14 for safety and policy compliance:

- scripts/anti_todo_card.py: change default state directory from Path.home() / '.andreessen-cards' to workspace-local (e.g. Path.cwd() / '.andreessen-cards') per R13.
- scripts/anti_todo_card.py: add path confinement/sanitization for --date and --file so paths cannot escape the base directory.
- Added `LICENSE` from upstream repository (`alirezarezvani/claude-skills` at `40b19f35dbeb`).

- 2026-12-28 (`README.md`): Converted dangling out-of-folder relative markdown links to plain text — SAFETY.md R9
