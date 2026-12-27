# Second review: `dashboard`

- Reviewer: independent AI second review (`research` subagent, Chunk 3, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### 2. `dashboard`
- **risk_class_declared:** B | **risk_class_recommended:** B
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (75 lines), `SKILL.md` (88 lines), `CHANGES.md` (13 lines), `LICENSE` (579 lines)
- **blockers:**
  - `SKILL.md:24-38, 64` & `source.json:55-58` (`SAFETY.md` §2.1, §4, §5, `R18`): The skill bundles no scripts and instead invokes unbundled code outside `working-folder` (`${CLAUDE_PLUGIN_ROOT}/scripts/webnovel.py`, `python -m dashboard.server`) and reads `${CLAUDE_PLUGIN_ROOT}/dashboard/frontend/dist/index.html`, while `source.json` declares `filesystem.read: "working-folder"` and neither the executed scripts nor `requirements.txt` are present/reviewed here. **Fix:** Either bundle and pin the reviewed code + `requirements.txt` in the skill folder, or explicitly declare the external plugin root path in `filesystem.read` and note that it requires the separately installed upstream plugin whose code is outside Darts' review scope.
- **notes:**
  - `source.json:38` has `"copyright": null`, though `LICENSE:566` states `Copyright (C) 2026  ricky-theseus`.
  - `LICENSE:570` specifies GPL v3 "or any later version" (`GPL-3.0-or-later` is more precise than `GPL-3.0`).
  - `SKILL.md:69` instructs verifying localhost endpoints (`/api/story-runtime/health`, `/api/preflight`) without declaring `curl` (non-blocking if checked via browser or Python).
  - Unpinned `pip install -r requirements.txt` was cleanly removed and documented in `CHANGES.md`.
- **summary:** Instructions cleanly avoid runtime package installs and default to read-only localhost serving, but executing unbundled external plugin scripts outside `working-folder` leaves code unreviewed and mismatches `filesystem.read`.
