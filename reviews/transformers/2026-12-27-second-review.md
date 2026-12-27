# Second review: `transformers`

- Reviewer: independent AI second review (`research` subagent, Chunk 9, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **SEE BELOW**

### `transformers`
- `risk_class_declared`: `C` | `risk_class_recommended`: `C`
- `verdict`: `APPROVE WITH NOTES`
- `files_read`: `source.json` (86L), `SKILL.md` (199L), `LICENSE.md` (21L), `CHANGES.md` (14L), `references/generation.md` (447L), `references/models.md` (363L), `references/pipelines.md` (325L), `references/review.md` (36L), `references/tokenizers.md` (444L), `references/training.md` (522L)
- `blockers`: `none`
- `notes`: (1) `references/models.md:239-245`, `tokenizers.md:261`, and `training.md:118-120` show `push_to_hub()` — consider adding explicit user-confirmation wording (`R21`) and listing Hub uploads in `destructive_actions`. (2) `SKILL.md:47,50,78` mention `hf auth login` (`~/.cache/huggingface/token`) and `HF_HOME` cache outside `working-folder`. (3) `references/training.md:466-475` shows optional `wandb` (defaults to `report_to="none"` elsewhere; `wandb.ai` not in `network`). (4) `SKILL.md:5` says `license: Apache-2.0 license` (library licence vs `LICENSE.md` MIT — worth noting in `CHANGES.md`). Strong `trust_remote_code=True` and token-scoping guidance; citation/arXiv section removed and optional installs pinned.
- `summary`: Clean, security-conscious Transformers v5 reference with exact pins matching `source.json` and strong Hub/token/remote-code guidance; minor notes on Hub uploads and cache paths.
