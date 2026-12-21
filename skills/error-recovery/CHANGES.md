# Changes from the original

**Skill:** `error-recovery`
**Original:** https://github.com/aden-hive/hive/tree/7a96ac2b50f2d2c4a59c5ebed3ccb93ac88d6868/core/framework/skills/_default_skills/error-recovery @ `7a96ac2b50f2d2c4a59c5ebed3ccb93ac88d6868`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-21 | `SKILL.md` | Replaced `{{max_retries_per_tool}}` with 3; labelled the sqlite step "Hive colonies only" and told the agent to escape single quotes; dropped the hive.colony-progress-tracker reference. | Unfilled template variable, SQL injection risk and a dangling reference | not yet |
