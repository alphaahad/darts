# Second review: `rag-eval`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `rag-eval`
- **risk_class_declared:** B | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (79), `LICENSE` (21), `SKILL.md` (95), `scripts/session_ingest.py` (171). (Total code: 171 lines.)
- **blockers:**
  - `SKILL.md:62,84-88` — **R19 / §10 step 5** (missing referenced files / broken skill): instructs using `scripts/eval_sweep.py`, `references/best-practices.md`, `references/evidence-base.md`, `assets/eval_config.template.yaml`, and `assets/gold_set.template.jsonl` — **none** of these files exist in `skills/rag-eval/`. **Fix:** Restore/bundle the missing files (and review them) or remove the broken workflow steps and update description/metadata to match what is actually shipped.
  - `source.json:47-64`, `SKILL.md:24,94` — **§4/§5 risk class & capability mismatch**: declared `risk_class: "B"` with `network: []`, yet reads `OPENROUTER_API_KEY` and `OPENAI_API_KEY` for remote LLM API sweeps and `SKILL.md:94` instructs web research via `tavily-search` or `firecrawl-research`. **Fix:** Reclassify to `C` and declare contacted API domains (`openrouter.ai`, `api.openai.com`) with justification, or restrict to local-only ingest.
  - `scripts/session_ingest.py:60-74,149-159` — **path/glob validation & filesystem scope**: `session_id` is interpolated directly into `rglob(f"{session_id}*.jsonl")` / `glob(f"{session_id}*")` without rejecting `..` or glob metacharacters, and `--path` accepts any arbitrary path outside declared `filesystem.read`. Also `SKILL.md:37,39` redirects output to `/tmp/rag-eval-bundle.json` (outside `filesystem.write: "working-folder"`). **Fix:** Validate `session_id` strictly (e.g., `^[A-Za-z0-9_-]+$`), constrain `--path` to allowed locations, and write output inside the working folder.
- **notes:**
  - `scripts/session_ingest.py:158` checks `".claude/projects" in str(path)` using forward slashes, which misclassifies Windows backslash paths as `"skill-studio"`.
- **summary:** Missing core script (`eval_sweep.py`) plus all referenced `references/` and `assets/` files leaves the skill non-functional and misdescribed. It also requires Class C reclassification for its LLM API credentials/web research tools and input-path hardening in `session_ingest.py`.
