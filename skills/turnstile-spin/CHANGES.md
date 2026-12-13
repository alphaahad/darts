# Changes from the original

**Skill:** `turnstile-spin`
**Original:** https://github.com/cloudflare/skills/tree/a1a43d22585ad23bc4e51dc45dd70be030315939/skills/turnstile-spin @ `a1a43d22585ad23bc4e51dc45dd70be030315939`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `scripts/persist-skill.sh`, `tests/test_persist_skill.py` | Removed `persist-skill.sh` (unpinned `git clone` into `.claude/skills/`) and its test | SAFETY.md R11, R14 | not yet |
| 2026-12-14 | `SKILL.md`, `README.md`, `tests/validation.md` | Removed Step 11, `curl` to `.claude/skills/` install instructions, and persistence tests | SAFETY.md R11, R14 | not yet |
| 2026-12-14 | `LICENSE` | Added: copied verbatim from repository root at pinned commit | CREDITS.md | not yet |
