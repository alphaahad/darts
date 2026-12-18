# Review checklist: `meeting-prep-live`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (path `skills/meeting-prep-live`)
- **Content SHA-256:** `e2b58b248189cbdd3ac39b48d09c68e26e6039bedebefc04485bd961506b809a`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 2 of 2 in full
- **Scan findings:** 0 hard failures; no findings. URL domains found: mohitagw15856.github.io (documentation/licence references only, not runtime network use)
- **Category (final):** `business/admin` (also: none)
- **Capabilities:** No code. Reads Google Calendar/Drive/Gmail and Slack via user connectors (network: google.com, slack.com); no credentials in the skill; writes nothing; no destructive actions - it never sends anything unasked.
- **Modifications:** None - copied verbatim, with the licence file.
- **Notes:** Class C: the skill reads Google Calendar/Drive/Gmail and Slack through user-installed MCP connectors (no bundled code). Read-only: anti-patterns forbid sending or creating anything without being asked. Domains declared at service level because the exact API endpoints are fixed by the connector, not by the skill. No env-var credentials in the skill (connector OAuth is external).

- **Sandbox:** pending (sign-off prep). **Second review:** pending.
