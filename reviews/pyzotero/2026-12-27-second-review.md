# Second review: `pyzotero`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `pyzotero`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `source.json` (83), `LICENSE.md` (21), `CHANGES.md` (14), `SKILL.md` (155), `references/authentication.md` (130), `references/cli.md` (121), `references/collections.md` (133), `references/error-handling.md` (79), `references/exports.md` (78), `references/files-attachments.md` (107), `references/full-text.md` (72), `references/mcp.md` (124), `references/pagination.md` (79), `references/read-api.md` (146), `references/saved-searches.md` (95), `references/search-params.md` (93), `references/tags.md` (94), `references/write-api.md` (149). (No bundled code files.)
- **blockers:** none
- **notes:**
  - `SKILL.md:54-56`, `references/cli.md:10-12`, `references/mcp.md:17-26` use `uv`/`uvx` and the `pyzotero` CLI; `source.json:50-52` lists only `executes_code: ["python"]` — consider adding `"uv"`/`"bash"`.
  - `references/tags.md:33-42` (`delete_tags`) and `references/saved-searches.md:42-61` (direct remote `DELETE /searches`) are destructive remote actions that do not yet repeat the explicit user-confirmation wording added to `write-api.md` and `collections.md`.
  - `references/cli.md:119` notes the official CLI stores its local key/server ID in `$XDG_CONFIG_HOME/pyzotero/local-api-key.json` (`~/.config/pyzotero/local-api-key.json`), and `references/mcp.md:120` mentions `PYZOTERO_LOCAL_SERVER_ID` (non-secret ID alongside `ZOTERO_LIBRARY_ID`/`ZOTERO_LIBRARY_TYPE`).
- **summary:** Prior Darts edits properly addressed `R24` citation insertion, removed unpinned `python-dotenv`, and added deletion confirmations to `write-api.md` and `collections.md`, with accurate `CHANGES.md` and modification notices. Only minor capability/documentation polish remains.
