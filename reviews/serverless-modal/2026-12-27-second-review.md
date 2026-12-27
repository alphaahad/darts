# Second review: `serverless-modal`

- Reviewer: independent AI second review (`research` subagent, Chunk 8, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `serverless-modal`
- **risk_class_declared / risk_class_recommended:** `C` / `C`
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (12 lines), `LICENSE` (21 lines), `SKILL.md` (337 lines), `source.json` (75 lines)
- **blockers:**
  - `source.json:49` (§5): Declares `executes_code: false` even though `SKILL.md:33-36,247-294` instruct executing `pip install`, `modal setup`, `modal run`, `modal deploy`, `modal app stop`, `modal volume rm`, and `modal secret create`. Fix: update `executes_code` to `["bash", "python"]` (or `["bash"]`).
  - `source.json:52` (§5): `SKILL.md:34` runs `modal setup`, which writes credentials to `~/.modal.toml` outside the declared `filesystem.write: "working-folder"`. Fix: declare `~/.modal.toml` or mark `modal setup` explicitly as user-run setup only.
  - `SKILL.md:43,293` (inline CLI secret): `modal secret create huggingface-secret HF_TOKEN=hf_xxxxx` passes a secret value directly on the CLI command line (shell history / process list). Fix: instruct creating secrets via the Modal web dashboard or stdin/env file rather than inline argv.
- **notes:** Strong existing safeguards: required cost estimate before every run (`SKILL.md:65-82`), browser-only billing warning (`SKILL.md:47,330`), explicit confirmation before `modal app stop` / `modal volume rm` (`SKILL.md:276`), and pinned `pip install modal==<pinned version>` (`SKILL.md:33,328`). Hardening notes: `SKILL.md:124-125,166-167,196` leave `.pip_install("torch")`, `.pip_install("transformers", ...)`, `.pip_install("vllm")` unpinned in remote container templates; `SKILL.md:129,303` `modal.Mount.from_local_dir(".", remote_path="/workspace")` risks uploading `.env`/`.git`/secrets (add `ignore=`); `SKILL.md:181-185` Pattern B `@modal.fastapi_endpoint` is unauthenticated by default; `SKILL.md:5` uses broad `allowed-tools: Bash(*)`; `source.json:61-63` `destructive_actions` omits `modal deploy` (`SKILL.md:248`); `source.json` omits `review.reviewers`.
- **summary:** Well-guarded Modal GPU guide with cost estimates and cleanup confirmations, but needs `source.json` capability declarations (`executes_code`, `~/.modal.toml`) updated and inline `modal secret create` secret examples fixed.
