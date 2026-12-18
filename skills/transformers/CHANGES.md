# Changes from the original

**Skill:** `transformers`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/157fc7be3a4b6784821be0b58fa19d69b26990e0/skills/transformers @ `157fc7be3a4b6784821be0b58fa19d69b26990e0`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-18 | `SKILL.md` | Removed the "Citing Scientific Agent Skills" section, which told the agent to insert a citation unasked and to fetch arXiv metadata | Unrequested citation insertion and network fetch (SAFETY.md R24, R12) | not yet |
| 2026-12-18 | `references/models.md` | Replaced `uv pip install "optimum-onnx[onnxruntime]"` with a note to install a pinned version in an isolated environment | Unpinned package install (SAFETY.md R11) | not yet |
| 2026-12-18 | `references/training.md` | Replaced `uv pip install optuna` and `uv pip install wandb` with pinned-install guidance | Unpinned package installs (SAFETY.md R11) | not yet |
| 2026-12-18 | `LICENSE.md` | Copied verbatim from the skill folder at the pinned commit | CREDITS.md §4 | — |
