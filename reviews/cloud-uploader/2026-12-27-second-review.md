# Second review: `cloud-uploader`

- Reviewer: independent AI second review (`research` subagent, Chunk 2, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `cloud-uploader`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** REQUEST CHANGES
- **files_read:** `CHANGES.md` (11), `LICENSE` (116), `SKILL.md` (346), `source.json` (74)
- **blockers:**
  - `SKILL.md:83,121-161` — R9 / SAFETY.md §10.5: references unbundled files (`${CLAUDE_PLUGIN_ROOT}/tools/cloud/upload_to_cloud.py`, `${CLAUDE_PLUGIN_ROOT}/requirements.txt`, `${CLAUDE_PLUGIN_ROOT}/reference/cloud/setup-guide.md`) and `get_python_command()` — cannot run standalone.
  - `SKILL.md:86` & `source.json:60` — R11 / §5: unpinned `pip install boto3`, while `source.json` has `installs_packages: []`.
  - `SKILL.md:49-69,83,98` & `source.json:52,59` — R13 / R18 / §5: reads `~/.bitwize-music/config.yaml` and uses `~/.bitwize-music/venv` outside `working-folder` (undeclared; `filesystem.read` is `"working-folder"`), and instructs storing plaintext `access_key_id` + `secret_access_key` in YAML (2 credentials per service in a file, `credentials: []`).
  - `SKILL.md:145-160` & `source.json:62` — R21 / §5: uploads files to R2/S3 including `--public` (`public-read`) without explicit user-confirmation gating, and `destructive_actions: []`.
- **notes:** Previous Darts edit (`CHANGES.md`, `SKILL.md:98`) fixed the key-printing `grep` command; CC0-1.0 licence permits changes. Soft references to `promo-director` / `release-director`. Recommend holding/rejecting unless bundled with its script, converted to env-var auth, pinned, and gated.
- **summary:** Incomplete extraction from the `bitwize-music` plugin; cannot run standalone and has unpinned `pip install boto3`, undeclared home-dir config/plaintext credential handling, and ungated public cloud uploads.
