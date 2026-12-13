# Changes from the original

**Skill:** `upgrading-dbt`
**Original:** https://github.com/dbt-labs/dbt-agent-skills/tree/b8facde20b7a92c40ce3e6b86b71c4b92aa44040/skills/dbt-migration/skills/upgrading-dbt @ `b8facde20b7a92c40ce3e6b86b71c4b92aa44040`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `SKILL.md` | Added modification notice documenting pre-installed CLI and pinned `pyyaml==6.0.2` requirements | SAFETY.md R11 | not yet |
| 2026-12-14 | `scripts/tools.py` | Required pre-installed `dbt-migrate-1x` (`DBT_MIGRATE_1X_BIN` or `PATH`) instead of unpinned `git+https` `uvx` fetch; required pre-installed `DBT_TARGET_BIN` instead of unpinned `uv pip install` of `dbt-core`/adapters; pinned `pyyaml==6.0.2` in usage text | SAFETY.md R11 | not yet |
| 2026-12-14 | `references/exec-local.md` | Pinned `pyyaml==6.0.2` in all `uv run --with` commands | SAFETY.md R11 | not yet |
| 2026-12-14 | `LICENSE` | Added: copied verbatim from the repository root at the pinned commit | CREDITS.md | not yet |
