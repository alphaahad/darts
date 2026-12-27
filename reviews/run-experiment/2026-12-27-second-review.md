# Second review: `run-experiment`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `run-experiment`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (81), `LICENSE` (21), `CHANGES.md` (14), `SKILL.md` (336). (No bundled code files.)
- **blockers:**
  - `source.json:49` — **§5 `executes_code` mismatch**: declares `executes_code: false`, yet the entire workflow executes `ssh`, `rsync`, `scp`, `git`, `screen`, `nvidia-smi`, `python`, `vastai`, `modal`, and `wandb` (`allowed-tools: Bash(*)`). **Fix:** Update `capabilities.executes_code` to `["bash", "python"]`.
  - `SKILL.md:134` — **R11** (unpinned package install): `ssh -p <PORT> root@<HOST> "pip install -q <remaining packages>"` instructs installing unpinned packages. **Fix:** Instruct pinning versions in phase 2 or installing from a locked/pinned requirements file.
  - `SKILL.md:332` — **R13** (inline CLI secret): `Run pip install vastai==<pinned version> && vastai set api-key YOUR_KEY` puts an API key inline on the command line (exposed in shell history/process list). **Fix:** Tell the user to configure the key interactively or via an env var/secret prompt rather than passing it inline.
- **notes:**
  - `SKILL.md:121-128`: Vast.ai `rsync` example includes `*.json`, `*.txt`, `*.sh` and excludes `.git`, `__pycache__`, `data/`, `wandb/`, `outputs/`, but does **not** exclude `.env*`, `*.key`, `*.pem`, or `.*` (unlike Option A at line 98). Recommend adding `--exclude='.*' --exclude='*.key' --exclude='*.pem'`.
  - `SKILL.md:23,25,49,208,259` delegate to external companion skills (`/serverless-modal`, `/vast-gpu`, `/monitor-experiment`), which are not bundled here.
  - Good Darts hardening already present in `CHANGES.md`: Feishu removed, confirmations added for git push / Vast.ai destroy / Modal runs, W&B key restricted to `WANDB_API_KEY` or `wandb login`.
- **summary:** Prior Darts edits addressed major `R14`/`R16`/`R21` risks, but `executes_code: false` still contradicts its shell/Python workflow, line 134 installs unpinned packages, and line 332 instructs passing a Vast.ai key inline on the CLI.
