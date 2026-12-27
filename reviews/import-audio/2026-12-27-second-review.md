# Second review: `import-audio`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `import-audio`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (75), `CHANGES.md` (11), `LICENSE` (116, CC0-1.0), `SKILL.md` (375)
- **blockers:**
  - `source.json:50-56,61-63` (`SAFETY.md` §5): capability declaration omits: (a) `filesystem.read` access to `~/Downloads` (and browser download dir via `find_studio_download`) and `~/.bitwize-music/config.yaml` (via MCP); (b) signed Suno CDN audio download domains fetched by `curl` at `SKILL.md:180` (beyond `suno.com`); (c) `destructive_actions` covering moving source files (`SKILL.md:82`), deleting original Studio downloads (`SKILL.md:213`, `rm "{file}"` after `cmp -s`), and spending Suno credits (`SKILL.md:170,221`). Fix: update `source.json` capabilities accurately.
  - `SKILL.md:81-82,113-114` (`R16` / shell safety): Step 4 `mv` does not verify whether `{resolved_path}/{filename}` already exists (despite line 260 stating overwrite confirmation), and `{resolved_path}` is unquoted on lines 81 and 113. Fix: quote `"{resolved_path}"` and add an existence check before `mv` in Step 4.
- **notes:** Strong credit-spend and Studio-import confirmation gates throughout lines 153, 170, 193, 201, 221, 226. `SKILL.md:114` (`unzip`) should inspect archive paths against zip-slip if handling untrusted zips. `SKILL.md:140` references `${CLAUDE_PLUGIN_ROOT}/reference/suno/mcp-api-mapping.md` outside the skill folder. `SKILL.md:228` (`workspaces-update-clips`) modifies user's Suno workspace automatically (stated free, reversible).
- **summary:** Thoughtfully credit-gated audio import workflow under `CC0-1.0`, needing updated `source.json` capabilities plus quoting and an overwrite check in Step 4.
