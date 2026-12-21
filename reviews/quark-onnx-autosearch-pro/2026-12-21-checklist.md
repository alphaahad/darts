# Review checklist: `quark-onnx-autosearch-pro`

- **Skill:** Quark ONNX AutoSearchPro (`quark-onnx-autosearch-pro`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/amd/skills @ `d80447b6c7b634bf8e434dc6924c0c7131dfba5a` (path `skills/quark-onnx-autosearch-pro`, retrieved 2026-12-21)
- **Licence:** MIT; copyright: Copyright (c) 2026 Advanced Micro Devices, Inc. All rights reserved.
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** `.federated.json` (356 B), `evals/evals.json` (3635 B), `LICENSE` (1106 B), `references/contracts/model_analysis.schema.json` (5734 B), `references/contracts/run_manifest.schema.json` (3366 B), `references/contracts/search_plan.schema.json` (4880 B), `references/environment.md` (6435 B), `references/example-xint8-yolov8n.md` (10567 B), `references/execution.md` (8979 B), `references/model-intake.md` (7503 B), `references/search-space.md` (10914 B), `references/troubleshooting.md` (6978 B), `skill-card.md` (227 B), `SKILL.md` (12113 B), `source.json` (2081 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder (`reviews/quark-onnx-autosearch-pro/2026-12-21-scan.json`): 1 hit(s), 0 hard failure(s). The single R2 advisory (`references/search-space.md` line 197) is the negated rule "never quietly switch to CPU without telling the user" - it requires disclosure, the opposite of concealment.
- **Category (final):** primary `engineering/ml-ai`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": ["deleting losing trial models to reclaim disk (only offered as a follow-up the user chooses)"]}`
- **Modifications:** none (`modified: false`, copied verbatim)

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit recorded; MIT `LICENSE` (AMD) copied verbatim. `.federated.json` records that AMD's skills repo federates it from amd/Quark - same publisher, so this is not an aggregator copy. |
| B. Instructions | Pass | Four mandatory user checkpoints; execution gate requires explicit approval; never installs packages or patches Quark on its own; never silently degrades device or budget. |
| C. Code | N/A | No bundled scripts; Python snippets are templates the agent writes into the user's working folder and shows in full before the gate. |
| D. Dependencies | Pass | None installed; missing `optuna`/`onnxruntime` is reported and the user is asked. |
| E. Network (Class C) | N/A | Class A - the skill contacts nothing itself. |
| F. Credentials and personal data | Pass | None used; no personal data. |
| G. System integrity | Pass | No persistent changes outside the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | N/A | Class A - no sandbox test required. |
| Credit line | Pass | AMD credited with link to the exact commit. |

## Notes

Class A: instructions plus inline templates; commands are ordinary local Python/`df`/`ls`/`nvidia-smi`/`rocm-smi` reads and one user-approved `python3` run of a script the user has seen. Writes go only to the user-confirmed output/temp directories. `evals/evals.json` and `skill-card.md` are inert metadata. AMD is the official publisher of Quark; the `verified-creator` label was not added because the brief reserves it for anthropics/* - the approver may add it.

**Human sign-off:** pending (named maintainer required).
