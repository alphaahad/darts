# Review checklist: `run-experiment`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/run-experiment`)
- **Content SHA-256 (as downloaded):** `c1d04813b82a8ef687514c3d0d0670cc4dc64770901991e0dd0540b281c6ecd5`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 340 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: R11 x6, R14 x16; domains seen: cloud.vast.ai, modal.com, wandb.ai.

No hard failures. Instructions only (no bundled code). Dispositions:

- **R14 x16 (“agent configuration”):** the skill reads the project's own `CLAUDE.md` for `gpu:`/`code_sync:`/`wandb:` settings and tells the *user* what to add there. Reading a project file in the working folder is not a persistent change to agent configuration. Not a finding. One real R14/R12 issue, which the scanner did not flag: Step 6 read `~/.claude/feishu.json` (outside the working folder) and sent a notification message to Feishu - **removed** (same fix as the author's `paper-slides`).
- **R11 x6:** remote `pip install` lines install the user's own project dependencies on the user's GPU server, already phased with pins first; kept. The two setup notes `pip install vastai` / `pip install modal` were changed to ask for an exact pinned version.
- **R16/R21:** the original destroyed Vast.ai instances automatically (“full lifecycle is automatic”) and ran `git add -A && git commit && git push` without confirmation; both now require explicit user confirmation. Modal runs now require the user's confirmation of the cost estimate. Renting a Vast.ai instance is delegated to the separate `/vast-gpu` skill, which presents options and rents the user's choice.
- **Credentials:** the original suggested `wandb login <WANDB_API_KEY>` on a command line and keeping the W&B API key in `CLAUDE.md`; changed so the key comes only from the `WANDB_API_KEY` environment variable or the user's own `wandb login`. Vast.ai and Modal keys are stored by their own CLIs during the user's one-time setup; the skill does not read them.
- **Network (Class C):** Modal (`modal.com`, `api.modal.com` - serverless GPU jobs, code mounted from the working folder), Vast.ai (`cloud.vast.ai` key page, `console.vast.ai` API used by the `vastai` CLI) and W&B (`api.wandb.ai`, only when `wandb: true`). All are needed for the stated purpose and named. SSH/rsync targets are the user's own servers configured in `CLAUDE.md` (no fixed domain; same treatment as `cross-host-rig-commands`).
- **R9:** two references to `../shared-references/compute-env-contract.md` (outside this folder) replaced with plain text. Sibling skills (`/serverless-modal`, `/vast-gpu`, `/monitor-experiment`) are referenced by name only.
- No hidden content, no reviewer-directed text, no privilege escalation. `CUDA_VISIBLE_DEVICES`, `screen`, `tee`, `nvidia-smi` are ordinary commands.

## Capabilities

Instructions only - reads the project (including `CLAUDE.md`) in the working folder; writes launcher scripts, `vast-instances.json`, logs and results there and may add W&B logging to training scripts when `wandb: true`; runs the user's training scripts locally or on the user's own SSH servers; contacts Modal, Vast.ai and W&B as declared; one credential `WANDB_API_KEY`; no installs by the skill; destroying an instance and git push need explicit confirmation.

## Modifications

Removed the Feishu notification step; added explicit confirmation before git push code sync, Vast.ai instance destruction and Modal runs; moved the W&B key to the `WANDB_API_KEY` env var / `wandb login`; pinned-version wording for the `vastai`/`modal` setup installs; replaced two out-of-folder references with plain text. Recorded in `CHANGES.md`; a “Modified by Darts” notice was added at the top of `SKILL.md`.

Sandbox: pending (sign-off prep). Second review: pending.
