# Review checklist: `deepseek-usage`

- **Skill:** DeepSeek Usage (`deepseek-usage`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/openminis/minisskills @ `a582ae4d07f719e93ccf21e7258645b72642415b` (path `deepseek-usage`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 OpenMinis`
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1066 B), SKILL.md (8272 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/deepseek-usage/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: platform.deepseek.com (usage dashboard), cdnjs.cloudflare.com (JSZip 3.10.1 script).
- **Category (final):** primary `engineering/ml-ai`, also: data/analyst.
- **Capabilities summary:** {"executes_code": ["bash", "javascript"], "filesystem": {"read": "working-folder", "write": "none"}, "network": ["platform.deepseek.com", "cdnjs.cloudflare.com"], "credentials": ["DEEPSEEK_EMAIL", "DEEPSEEK_PASSWORD"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: drives the user's own DeepSeek account through a browser session with two declared environment variables (email and password) and reads the session token from page localStorage. The JSZip library is loaded at runtime from cdnjs pinned to 3.10.1; it runs in the DeepSeek page context, so the CDN is declared as a network domain and is a supply-chain consideration for sign-off. The skill warns against printing the plaintext API key from the exported CSV; no data is sent anywhere except to DeepSeek itself.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
