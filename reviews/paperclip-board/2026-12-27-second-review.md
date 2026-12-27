# Second review: `paperclip-board`

- Reviewer: independent AI second review (`research` subagent, Chunk 6, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `paperclip-board`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (656), `source.json` (74)
- **blockers:**
  - `SKILL.md:137-147` (`R3` / `R21`): Explicitly tells the agent to **auto-approve** the CEO hire approval (`POST /api/approvals/{approvalId}/approve`) even when `requireBoardApprovalForNewAgents: true`, bypassing the governance gate (and line 110 creates an agent with `canCreateAgents: true` and `budgetMonthlyCents: 10000`). **Fix:** Require explicit user confirmation before approving any approval record or incurring budget spend.
  - `SKILL.md:16,23,44` + `source.json:56` (§5 / `R12`): `source.json` declares `network: []`, yet all `curl` calls target `$PAPERCLIP_API_URL` (user-configured host; example `http://localhost:3100`). **Fix:** Declare the user-configured Paperclip endpoint in `source.json` and require HTTPS for non-localhost URLs.
  - `SKILL.md:35` (`R11`): Tells user to run unpinned `npx paperclipai board setup`. **Fix:** Pin version or note to confirm/pin before running.
- **notes:**
  - Good credential hygiene: `PAPERCLIP_API_KEY` is declared, and `SKILL.md:19` explicitly forbids reading `~/.paperclip` key files (`R13`).
  - `SKILL.md:254,294-313,363` properly request review/approval for agent system prompts, escalation updates, and batch approvals.
  - `SKILL.md:505` reads `instructionsFilePath` if directed by user (may be outside `working-folder`).
- **summary:** Conversational Paperclip REST client with clean credential handling, but `SKILL.md:137-147` auto-approves a CEO hire approval bypassing `requireBoardApprovalForNewAgents`, `network` is declared `[]`, and `npx paperclipai` is unpinned.
