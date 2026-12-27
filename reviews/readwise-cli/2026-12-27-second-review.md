# Second review: `readwise-cli`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `readwise-cli`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (76), `LICENSE` (21), `CHANGES.md` (3), `SKILL.md` (239). (No bundled code files.)
- **blockers:**
  - `SKILL.md:21-24` — **R13 / credential hygiene**: instructs "ask the user for their Readwise access token... then run: `readwise login-with-token <token>`". Asking for a raw token in chat and passing it as a CLI argument exposes it in transcripts, shell history, and process lists. **Fix:** Instruct the user to run `readwise login-with-token` interactively or supply the token in their own terminal outside the agent chat/command line.
  - `source.json:48` — **§5 `executes_code` mismatch**: declares `executes_code: false`, yet the entire skill runs `npm` and `readwise` CLI commands (`SKILL.md:18,23,30-238`). **Fix:** Update `capabilities.executes_code` to `["bash", "node"]` (or appropriate repo convention covering `npm`/`readwise`).
- **notes:**
  - `SKILL.md:5` modification notice mentions pinning the CLI install, while `CHANGES.md` also notes adding the `readwise-delete-highlight` confirmation requirement — align the top notice for completeness.
  - `SKILL.md:110-127` performs remote state changes (`reader-move-documents`, `reader-bulk-edit-document-metadata`, `reader-remove-tags-from-document`); consider adding confirmation wording for bulk edits/archiving alongside `readwise-delete-highlight` (lines 180-184).
  - `source.json:50-51` says `filesystem.read/write: "none"`, though `@readwise/cli` persists local auth config on login and `reader-export-documents` is intended for downloading a ZIP export.
- **summary:** Pinning (`@readwise/cli@0.5.11`) and deletion confirmation are already in place, but `readwise login-with-token <token>` leaks secrets via chat/CLI arguments and `executes_code: false` contradicts the skill's CLI execution.
