# Second review: `ablation-planner`

- Reviewer: independent AI second review (`research` subagent, Reclassified Set 1)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist, audit, or sandbox report; did not write or contribute to this skill.

### `ablation-planner`
- **risk_class_declared**: `B`
- **risk_class_recommended**: `C`
- **verdict**: `REQUEST CHANGES`
- **files_read**:
  - `skills/ablation-planner/SKILL.md` (123 lines)
  - `skills/ablation-planner/source.json` (75 lines)
  - `skills/ablation-planner/LICENSE` (21 lines)
- **blockers**:
  1. `skills/ablation-planner/source.json:49` — `SAFETY.md` §4 ("Network through the agent's own tools", 2026-12-21): `SKILL.md:5,33` invokes `mcp__codex__codex` / `mcp__codex__codex-reply` (a user-installed MCP server acting on an account/API) and `SKILL.md:26` optionally reads W&B. Exact fix: change `"risk_class": "B"` to `"risk_class": "C"`.
  2. `skills/ablation-planner/source.json:51` — `SAFETY.md` §5 (`executes_code`): `source.json` declares `"executes_code": false`, but `SKILL.md:5,109-111` instructs the agent to create and run ablation configs/scripts and smoke tests via `Bash(*)`. Exact fix: update `"executes_code"` in `source.json` to `["bash"]` (or `["bash", "python"]` if Python scripts are run).
- **notes**:
  - No R1–R24 instruction, hidden-content, credential, or provenance issues found.
  - MIT license and `Copyright (c) 2026 wanshuiyin` match `LICENSE`; author `Yang Ruofeng` is properly credited.
- **summary**: Benign ML ablation-study planning skill with clean instructions and valid MIT provenance, but its `source.json` under-declares `risk_class` (`B` instead of `C` for Codex MCP tool use) and `executes_code` (`false` despite running ablation smoke tests/experiments via `Bash`).

---
