# Second review: `huggingface-hf-jobs`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `huggingface-hf-jobs`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (80), `LICENSE` (201, Apache-2.0), `SKILL.md` (97)
- **blockers:**
  - `SKILL.md:64,83,94-97` (`R21`/`R16`): only asks to `"confirm GPU cost with the user before long runs"`. `hf_job_run` (any billed flavor), `hf_job_schedule` (recurring billed jobs), and `hf_job_cancel` (terminating live/scheduled jobs) all incur spend or mutate cloud state. Fix: add explicit confirmation wording covering job submission, recurring schedules, and cancellations (matching `source.json:63`).
  - `source.json:36` (`CREDITS.md` §12): `copyright` contains garbage extracted from Apache-2.0 text (`"\"Licensor\" shall mean the copyright owner or entity authorized by"`). Fix: set to `null`.
- **notes:** Strong secret-handling guidance (`SKILL.md:22` warns against placing tokens in `script`/`env`/`command`). `SKILL.md:37` notes `script` may be an `https://` URL (note remote code trust boundary) and `SKILL.md:38` shows unpinned `dependencies=["datasets", "polars"]`. `hf_job_schedule` creates persistent remote cloud schedules (noted as `persistent_changes: false` for local OS).
- **summary:** Concise, well-designed MCP Jobs guide with good token hygiene, needing broader confirmation gates for billed/scheduled/canceled jobs and a cleaned `copyright` field in `source.json`.
