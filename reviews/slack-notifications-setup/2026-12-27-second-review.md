# Second review: `slack-notifications-setup`

- Reviewer: independent AI second review (`research` subagent, Chunk 8, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REJECT**

### `slack-notifications-setup`
- **risk_class_declared / risk_class_recommended:** `C` / **Rejected (exceeds Class C)**
- **verdict:** `REJECT`
- **files_read:** `LICENSE` (190 lines), `SKILL.md` (225 lines), `source.json` (73 lines)
- **blockers:**
  - `SKILL.md:131-140` (`R13` / §5): Drives the user's logged-in Chrome browser via `hive-browser evaluate` to **scrape live `xoxb-…` (Bot OAuth) and `xapp-…` (App-Level) tokens directly from DOM `<input>` values into LLM context** and stores both via `sentinel_setup`, violating `R13` (reading tokens from browser data; §5 caps credentials at 1 user-supplied env var per service). `source.json:58` declares `credentials: []`.
  - `SKILL.md:160,170,180` (§5 / inline CLI secret): Executes `curl` with inline `-H 'Authorization: Bearer xoxb-…'`, exposing live bot tokens on the command line / process list.
  - `source.json:49,60,61` (§5): Declares `executes_code: false`, `persistent_changes: false`, and `destructive_actions: []` while running arbitrary JS (`hive-browser evaluate`) in the user's Chrome, running `curl`, creating a persistent Slack OAuth app with broad scopes (`channels:manage`, `channels:history`, `groups:history`, `chat:write.public`), storing persistent credentials, creating a public channel (`"is_private":false`), and posting a message.
  - `SKILL.md:47-197` (`R16` / `R21`): Creates/installs a Slack app (`Install to Workspace → Allow`), creates a public channel, invites the bot, enables Sentinel, and sends a Slack test message without explicit user confirmation before each action.
- **notes:** Also requires unbundled `hive.browser-automation` skill and `sentinel_setup` tool (non-functional outside `aden-hive/hive`). `source.json` omits `review.reviewers`.
- **summary:** Hard reject under `R13`, `R16`/`R21`, and §5: automates the user's real Chrome session to extract two live Slack OAuth tokens from the DOM into LLM context, passes tokens inline to `curl`, and installs/configures a Slack app without confirmation.
