# Second review: `paper-slides`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `paper-slides`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (12), `LICENSE` (21), `SKILL.md` (627), `source.json` (76)
- **blockers:**
  - `SKILL.md:451` (also `SKILL.md:472`) — **`R11` / §5**: Instructs unpinned runtime install `python3 -c "import pptx" 2>/dev/null || pip install python-pptx` while `source.json:60` declares `installs_packages: []`. **Fix:** Remove auto-install and instruct the user to install a pinned version (e.g., `python-pptx==<exact>`) after confirmation, or pin and declare it in `source.json`.
  - `SKILL.md:60,82,373-406` + `source.json:54-58` (§5 / `R12`): Reads `$HOME/.aris/repo` (outside `working-folder`), accepts arbitrary `http(s)` URLs in `--style-ref`, and sends `SLIDE_OUTLINE.md` + LaTeX frames to `mcp__codex__codex`, while `source.json` declares `network: []` and `filesystem.read: "working-folder"`. **Fix:** Update `source.json` declarations and gate outbound MCP review / URL fetch.
  - `SKILL.md:145` + `source.json:62-64` (`R16`): `destructive_actions` promises confirmation/backup before replacing existing slides, yet Phase 0 step 3 runs before the Phase 1 checkpoint with no confirmation prompt. **Fix:** Confirm before moving/overwriting an existing `slides/` directory.
- **notes:**
  - `SKILL.md:627` documents an `auto proceed` parameter to skip checkpoints (default `false` at line 40; caution against skipping user confirmation gates, `R3`).
  - `SKILL.md:340-341` uses `ln -sf ../paper/figures/*.pdf slides/figures/` at runtime (user project directory, not skill folder; Windows compatibility note).
- **summary:** Comprehensive Beamer + PPTX talk generator whose Feishu exfiltration step was already removed (`CHANGES.md`), but still contains an unpinned `pip install python-pptx` (`R11`), undeclared MCP/network/`$HOME/.aris/repo` access, and unconfirmed Phase 0 backup replacement.
