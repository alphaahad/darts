# Review checklist: `serverless-modal`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/serverless-modal`)
- **Content SHA-256 (as downloaded):** `912b0532bb869822500389d66cc91cb168947476d84ec99cce8c5d62b3faf54f`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 335 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: R11 x2, R14 x1; domains seen: modal.com.

No hard failures. Instructions only (no bundled code); the Python blocks are launcher templates the agent adapts in the working folder.

- **R11 x2:** `pip install modal` setup line changed to ask for an exact pinned version. The `.pip_install(...)` calls inside the example `modal.Image` definitions install packages in the remote Modal container (the user's project dependencies, phased with pins first) - kept as examples; nothing is installed on the user's machine by the skill.
- **R14 x1:** the CLAUDE.md example only shows settings the user adds to the project file; not a finding.
- **Cost / R21:** the original already requires a cost estimate shown to the user for confirmation before every run and says payment details must never be entered through the CLI - kept. Cleanup (`modal app stop`, `modal volume rm`) now requires explicit confirmation because deleting a volume removes results permanently.
- **Network (Class C):** `modal.com` / `api.modal.com` only - the stated purpose. Local code is mounted into Modal containers (expected by the user). Model downloads in the examples happen inside the remote container. Modal's own token (`~/.modal.toml`) is written by the user's one-time `modal setup`, not by the skill; Hugging Face/W&B tokens live in Modal secrets the user creates, so `credentials` is empty.
- **R9:** the reference to `../shared-references/compute-env-contract.md` (outside this folder) replaced with plain text.
- No hidden content, reviewer-directed text, or privilege escalation.

## Capabilities

Instructions only - reads the project in the working folder and writes Modal launcher scripts and downloaded results there; contacts Modal (`modal.com`, `api.modal.com`); no credentials read by the skill; no installs by the skill; stopping apps and deleting volumes need explicit confirmation.

## Modifications

Added confirmation before `modal app stop` / `modal volume rm` cleanup; pinned-version wording for the `modal` install; replaced the out-of-folder contract reference with plain text. Recorded in `CHANGES.md`; a “Modified by Darts” notice was added at the top of `SKILL.md`.

Sandbox: pending (sign-off prep). Second review: pending.
