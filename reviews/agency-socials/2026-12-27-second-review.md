# Second review: `agency-socials`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `agency-socials`
- **risk_class_declared:** C | **risk_class_recommended:** C (agree; Playwright fetches Google Fonts and jsDelivr at render time)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (131), `source.json` (78)
- **blockers:**
  1. `source.json:53` (`SAFETY.md` §5) — `capabilities.filesystem.read: "working-folder"` under-declares reads from `~/Desktop` (`SKILL.md:74-75,87` writes HTML and expects the speaker photo in `~/Desktop`, then loads it via `file:///path/to/html`). **Fix:** declare `filesystem.read: ["working-folder", "~/Desktop"]` (or switch paths to the working folder).
  2. `SKILL.md:79` (`SAFETY.md` §5 / `R11`) — executes `require('playwright')` with `installs_packages: []` and no pre-installed/pinned-version statement. **Fix:** state that it requires pre-installed `playwright` (or pin a version if installed).
- **notes:**
  - `SKILL.md:76` uses `osascript` to read the macOS clipboard (`«class PNGf»`) — `osascript` is declared, but clipboard access should be explicitly noted (and is macOS-only).
  - `SKILL.md:66` references an unbundled external file (`lab-meeting.html template in youtube-uploader`).
- **summary:** Simple HTML-to-PNG asset generator with declared font CDN access; needs `filesystem.read` expanded to include `~/Desktop` and clarification of the `playwright` dependency.
