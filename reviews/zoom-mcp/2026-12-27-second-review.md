# Second review: `zoom-mcp`

- Reviewer: independent AI second review (`research` subagent, Chunk 10, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `zoom-mcp`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `CHANGES.md` (15), `LICENSE` (212), `RUNBOOK.md` (66), `SKILL.md` (231), `source.json` (82), `concepts/mcp-architecture.md` (94), `concepts/oauth-setup.md` (204), `examples/create-zoom-doc.md` (52), `examples/meeting-lifecycle.md` (52), `examples/search-and-act.md` (89), `examples/transcript-retrieval.md` (106), `references/error-codes.md` (59), `references/tools.md` (149), `troubleshooting/common-errors.md` (130), `whiteboard/SKILL.md` (99), `whiteboard/references/authentication-and-identifiers.md` (56), `whiteboard/references/tools.md` (23)
- **blockers:**
  - `source.json:61-67`, `concepts/oauth-setup.md:196-202`, `whiteboard/SKILL.md:40` — **§5 / R13**: Declares 5 env-var credentials for Zoom (`ZOOM_MCP_ACCESS_TOKEN`, `ZOOM_DOCS_MCP_ACCESS_TOKEN`, `ZOOM_CLIENT_ID`, `ZOOM_CLIENT_SECRET`, `ZOOM_REFRESH_TOKEN`), exceeding the maximum of **1 user-supplied env var per declared service** (`zoom.us` alone uses 3). In addition, `whiteboard/SKILL.md:40` references a 6th undeclared env var `ZOOM_WHITEBOARD_MCP_ACCESS_TOKEN`. **Fix:** Limit credentials to at most 1 user-supplied env var per declared service/endpoint and reconcile `whiteboard/SKILL.md`.
  - `concepts/oauth-setup.md:64-86,136-138` — **R12 / §5 / R13**: Recommends **`webhook.site`** (a third-party public capture service not declared in `source.json:network`) to capture sensitive OAuth `code` and `state` redirect callbacks. **Fix:** Remove the `webhook.site` option and retain only `localhost` / user-controlled callback endpoints.
  - `concepts/oauth-setup.md:32-33,124-127,183-186` & `source.json:51` — **R13 / §5**: Instructs pasting OAuth `code`/`state` into Claude (`lines 32-33`), passes `CLIENT_ID:CLIENT_SECRET` and `REFRESH_TOKEN` inline in `curl -u ... -d ...` CLI args (leaking secrets to shell history/process lists), and declares `executes_code: false` despite `curl`/bash snippets in `RUNBOOK.md` and `oauth-setup.md`. **Fix:** Avoid inline CLI/chat secrets (use env/netrc/stdin outside chat) and update `executes_code`.
- **notes:**
  - `LICENSE:205-212`: same garbled upstream trailing text after Apache-2.0 appendix.
  - `examples/create-zoom-doc.md`: calls remote write tool `create_file_with_content` without an explicit confirmation reminder.
  - `SKILL.md:22`: generic notice wording vs `CHANGES.md` (R9 link stripping).
- **summary:** Comprehensive Zoom MCP reference, blocked by exceeding the 1-credential-per-service cap (5 declared + 1 undeclared), recommending `webhook.site` for OAuth code capture, inline `curl` secrets, and `executes_code: false` mismatch.
