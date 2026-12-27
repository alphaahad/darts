# slack-notifications-setup

- **Source:** `https://github.com/aden-hive/hive` (`core/framework/skills/_default_skills/slack-notifications-setup`, Apache-2.0) — see `reviews/slack-notifications-setup/2026-12-27-second-review.md`
- **Date:** 2026-12-27 (rejected following independent second review)
- **Decision:** Rejected.
- **Rule(s):** R13, R16, R21, §5
- **Reason:** Drives the user's logged-in Chrome browser (`hive-browser evaluate`) to scrape live `xoxb-` and `xapp-` Slack tokens from DOM inputs into LLM context and passes bot tokens inline to `curl`; declares `executes_code: false`, `credentials: []`, `persistent_changes: false`, and `destructive_actions: []` while creating/installing a Slack app with broad scopes, creating a public channel, and posting a message without explicit per-action user confirmation. Also depends on unbundled `hive.browser-automation` and `sentinel_setup`.
