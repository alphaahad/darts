# Review checklist: `dns-lookup`

- **Skill:** DNS Lookup (`dns-lookup`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/dns-lookup`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE (1071 B); SKILL.md (4848 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings (0 hard failures). Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `engineering/devops`, also `["everyday/digital-help"]`. Proposed data/analyst corrected: DNS/domain diagnosis is devops work, useful to everyone.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": ["dns.google", "cloudflare-dns.com", "rdap.org"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
- **Safety notes:** No instruction overrides the user, hides activity or skips safety checks (R1-R3); no fetch-and-obey outside content (R4); no reviewer-addressed text (R5); no hidden or encoded content (R6-R7); no binaries or links outside the folder (R8-R9); well under the size limits (R10). No credential store, persistence or privilege requirement beyond the notes above. No code in this folder was executed.
- **Network justification (Class C):** `dns.google` - Google DNS-over-HTTPS resolver for the records lookup (the skill's core task); `cloudflare-dns.com` - second public DoH resolver used as the propagation cross-check; `rdap.org` - RDAP bootstrap for domain registration facts. Read-only HTTPS lookups; only the queried domain name is sent; no credentials; no telemetry.
- **Human sign-off:** pending (named maintainer required).
