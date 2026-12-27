# Second review: `tamarind`

- Reviewer: independent AI second review (`research` subagent, Chunk 9, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **SEE BELOW**

### `tamarind`
- `risk_class_declared`: `C` | `risk_class_recommended`: `C`
- `verdict`: `REQUEST CHANGES`
- `files_read`: `source.json` (79L), `SKILL.md` (214L), `LICENSE.md` (21L), `CHANGES.md` (18L), `references/api_reference.md` (189L), `references/examples.md` (119L), `references/tool_catalog.md` (61L), `references/workflows.md` (261L)
- `blockers`:
  - `SKILL.md:94-97,156-163,170-174`, `references/workflows.md:56-70,193-215`, `references/api_reference.md:25-26,29` (`SAFETY.md` R16/R21 & §5): submits billable cloud compute jobs/batches/pipelines and documents `POST /stop-job`, `DELETE /delete-job`, and `DELETE /delete-file`, yet `SKILL.md` has no explicit per-action user confirmation gate before spending credits or deleting jobs/files, and `source.json:67` lists `destructive_actions: []`. **Fix:** add explicit user-confirmation wording in `SKILL.md` before submitting paid jobs/batches/pipelines or calling delete/stop endpoints, and list them in `source.json` `destructive_actions`.
- `notes`: `docs.tamarind.bio` doc links appear (`SKILL.md:45-46`, `api_reference.md:166`, `tool_catalog.md:57`) without being in `source.json` `network` (docs-only). `TAMARIND_BASE_URL` env var (`SKILL.md:56-58`, `workflows.md:27`) is honored without asserting `https://` before sending `TAMARIND_API_KEY`. `SKILL.md:9` names `skill-author: Tamarind Bio` while `source.json:30-36` only credits `K-Dense` (`CREDITS.md` §5 co-author note). `SKILL.md:48` R23 disclaimer is good; `workflows.md:109` checks `https://` before downloading signed URLs without API key. `SKILL.md:73` mentions installing a pinned `requests` version without naming one.
- `summary`: Well-documented structural-biology API skill with a strong R23 boundary and safe polling/download recipes, blocked on missing explicit user-confirmation gates for billable cloud submissions and destructive delete endpoints.
