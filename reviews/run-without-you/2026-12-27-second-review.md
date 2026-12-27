# Second review: `run-without-you`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `run-without-you`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (78), `LICENSE` (21), `README.md` (27), `SKILL.md` (79), `scripts/cron_validator.py` (134), `scripts/deployment_builder.py` (139), `scripts/next_directions_writer.py` (110). (Total code: 383 lines; max file: 139 lines.)
- **blockers:**
  - `SKILL.md:18`, `README.md:27`, `scripts/deployment_builder.py:75`, `scripts/next_directions_writer.py:50,89` — **R9 / §10 step 5** (paths escaping the skill's own folder & broken runtime):
    - `SKILL.md:18` links `../../references/loops-and-workflows.md` (outside skill folder).
    - `README.md:27` links `../../references/cma-primitives.md` (outside skill folder).
    - `scripts/next_directions_writer.py:50` reads `Path(__file__).resolve().parents[3] / "assets" / "NEXT-DIRECTIONS.template.md"` — crashes on **every** normal run (`FileNotFoundError`).
    - `scripts/deployment_builder.py:75` and `scripts/next_directions_writer.py:89` read `parents[3] / "assets" / "example-build-sheet.json"` — crashes on `--sample`.
    - **Fix:** Bundle the required template/sample assets inside the skill folder (updating paths to stay self-contained), remove broken `../../references/` links (and note `goal_state.py` / `wrap-up` at `SKILL.md:53` are external).
- **notes:**
  - `scripts/deployment_builder.py:47,52`: The generated `curl` snippet sends `x-api-key: $ANTHROPIC_API_KEY` to `"$ANTHROPIC_BASE_URL/v1/deployments"`. Using hardcoded `https://api.anthropic.com/v1/deployments` prevents accidental redirect/leakage of the API key via an overridden or unset env var; also line 50 hardcodes `@./my-agent/payloads/deployment.json` instead of the actual `--out` path.
  - `source.json:61` notes user confirmation before creating/running managed-agent deployments, while `SKILL.md` does not explicitly state that confirmation gate (`R21` / T14 — especially important since `SKILL.md:61` notes there is no spend cap inside CMA).
  - `scripts/cron_validator.py` is clean stdlib-only validation logic.
- **summary:** The scripts themselves have no malicious behaviour, but `R9` out-of-folder `parents[3]` reads break `next_directions_writer.py` completely and both `--sample` paths. Fix self-contained assets/links, hardcode `https://api.anthropic.com` in the curl snippet, and add explicit confirmation text in `SKILL.md`.
