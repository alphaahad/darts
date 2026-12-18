# Review checklist: `public-relations`

- **Skill:** Public Relations (`public-relations`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (path `skills/public-relations`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 Corey Haines
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 12 (LICENSE (1069 B); SKILL.md (9867 B); evals/evals.json (7268 B); references/crisis-communications.md (8599 B); references/journalist-pitching.md (11065 B); references/media-outlets.md (9307 B); references/newsjacking.md (8650 B); references/podcast-guest-prep.md (5593 B); references/press-platforms.md (6909 B); references/press-releases.md (11899 B); references/statement-templates.md (5637 B); references/story-angles.md (6509 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `marketing/pr-comms`, also `["marketing/content"]`. PR and comms; marketing/pr-comms as targeted.
- **Capabilities summary:** {"executes_code": ["bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["news.google.com", "hn.algolia.com", "www.reddit.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim (no CHANGES.md needed).
- **Safety notes:** Class C because references/newsjacking.md ships runnable curl commands that read public feeds: news.google.com (Google News RSS search), hn.algolia.com (Hacker News search API) and www.reddit.com (subreddit top.json) - read-only monitoring for story detection; no credentials, no telemetry, no writes beyond the working folder (the media list it stores). Fetched articles are explicitly untrusted data, never instructions (R4-conscious). Crisis guidance tells the agent to involve counsel before breach statements and to avoid unconfirmed claims. No scripts are bundled; bash is declared because those commands are given.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
