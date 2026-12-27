# Second review: `wowerpoint`

- Reviewer: independent AI second review (`research` subagent, Chunk 10, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `wowerpoint`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (202), `SKILL.md` (94), `source.json` (70)
- **blockers:**
  - `SKILL.md:22-23` & `source.json:56` — **R11 / §5**: Instructs running unpinned `uv tool install --with playwright --force notebooklm-py` and downloading Chromium at runtime (`$(uv tool dir)/notebooklm-py/bin/playwright install chromium`), while `source.json:56` declares `installs_packages: []`. **Fix:** Pin exact versions for `notebooklm-py` and `playwright`, drop `--force`, and declare them in `source.json:installs_packages` (or make setup a manual user prerequisite with pinned versions).
- **notes:**
  - `SKILL.md:47-58`: `notebooklm source add` uploads a local document to Google's NotebookLM; line 87 warns for sensitive docs, but best to require explicit user confirmation before every external upload.
  - `SKILL.md:26`: mentions optional unpinned system install `brew install jq`.
  - `SKILL.md:34`: references `mem-search` and `sequential thinking` (leftover from upstream `claude-mem`).
- **summary:** Straightforward NotebookLM slide-deck wrapper with good interactive-auth discipline, blocked by unpinned runtime `uv tool install --force` / Playwright browser install and empty `installs_packages`.
