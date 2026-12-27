# Second review: `huggingface-spaces`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `huggingface-spaces`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (81), `CHANGES.md` (18), `LICENSE` (201, Apache-2.0), `README.md` (9), `SKILL.md` (243), `references/3d-cuda-extensions.md` (111), `references/3d-generation.md` (98), `references/3d-gsplat.md` (53), `references/3d-models.md` (229), `references/3d-outputs.md` (114), `references/buckets.md` (89), `references/debugging.md` (236), `references/gradio.md` (200), `references/grants.md` (63), `references/inference-providers.md` (97), `references/known-errors.md` (234), `references/requirements.md` (171), `references/zerogpu.md` (349)
- **blockers:**
  - `SKILL.md:15` vs `source.json:61` (`SAFETY.md` §5): instructs `pip install huggingface_hub==2.7.0`, but `source.json` has `installs_packages: []`. Fix: declare `["huggingface_hub==2.7.0"]`.
  - `SKILL.md:19`, `references/gradio.md:5`, `README.md:6` (`R11`, `R14`): instructs installing unreviewed/unpinned third-party skills globally (`hf skills add hf-cli --claude --global`, `hf skills add huggingface-gradio --claude --global`, `hf skills add huggingface-spaces --claude --global`). Fix: remove auto-install commands (link as docs or note user-managed install).
  - `SKILL.md:16,88` & `references/buckets.md:85` (`R13` hygiene): demonstrates passing secrets inline on CLI (`--token`, `--secrets KEY=val`, `hf spaces secrets set <id> HF_TOKEN=<token>`). Fix: instruct using HF web UI / stdin / env var instead of inline CLI secrets.
  - `SKILL.md:78,171,213-214`, `references/debugging.md:181,223,233`, `references/grants.md:55` (`R21`/`R16`): `source.json:64` claims `(after user confirms)`, yet only buckets (`SKILL.md:217`, `buckets.md:5`) explicitly ask confirmation; Space creation/upload, secret updates, dev-mode toggling, factory reboots, and public grant Discussion posts lack explicit confirmation wording. Fix: add explicit confirmation gates in `SKILL.md` and the corresponding reference sections.
- **notes:**
  - `references/debugging.md:171,191`: SSH dev-mode example generates passphrase-less `~/.ssh/hf_dev` (`-N ''`) with `StrictHostKeyChecking=accept-new`.
  - `references/3d-models.md:42-47`: user-Space `requirements.txt` example points to third-party personal GitHub release `.whl` URLs (`LDYang694/Storages`, `adithyaxx/flash-attention`) without SHA-256 hashes.
  - `references/known-errors.md:104`: `torch.load` `weights_only=False` monkey-patch (pickle RCE risk, qualified `"For trusted upstream checkpoints"`).
  - `references/3d-gsplat.md:23`: unpinned `git+https://github.com/graphdeco-inria/diff-gaussian-rasterization.git`; `known-errors.md:92` and `3d-models.md:128` use `<commit-sha>` placeholders. Various user-Space app examples use runtime `pip install` / `os.system` / `trust_remote_code=True`.
  - `references/debugging.md:110,192` and `references/requirements.md:61` reference `*.hf.space`, `ssh.hf.space`, and `pypi.org` beyond `huggingface.co`.
  - `SKILL.md:6` & `CHANGES.md` still say `Modified by Skilling`.
- **summary:** Rich official Spaces guide, but needs `installs_packages` updated, global `hf skills add` commands removed, inline CLI secret examples replaced, and explicit confirmation gates added for Space mutations.
