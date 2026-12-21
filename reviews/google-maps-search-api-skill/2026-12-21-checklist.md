# Review checklist: `google-maps-search-api-skill`

- **Skill:** Google Maps Search (BrowserAct API) (`google-maps-search-api-skill`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/browser-act/skills @ `593316aa0f8ccd88bdf745c92b24a50641701973` (path `solutions/lead-generation/google-maps-search-api-skill`, retrieved 2026-12-21)
- **Licence:** MIT; copyright: Copyright (c) 2026 BrowserAct
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** `CHANGES.md` (774 B), `LICENSE` (1067 B), `scripts/google_maps_search_api.py` (4555 B), `SKILL.md` (6267 B), `source.json` (2086 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder (`reviews/google-maps-search-api-skill/2026-12-21-scan.json`): 0 hit(s), 0 hard failure(s). No hits.
- **Category (final):** primary `sales/sdr`, also `data/analyst`, `business/strategy`.
- **Capabilities summary:** `{"executes_code": ["python"], "filesystem": {"read": "none", "write": "none"}, "network": ["api.browseract.com"], "credentials": ["BROWSERACT_API_KEY"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** Yes - fixed the unreachable result-fetch code in the script; top notice (`modified: true`, `CHANGES.md`). MIT allows the change; changes stay under MIT.
- **Sandbox:** pending (sign-off prep). Second review: pending.

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit recorded; MIT `LICENSE` (BrowserAct) copied verbatim; vendor's own repo. |
| B. Instructions | Pass | No override/hide/fetch-and-obey/reviewer text. Retry is bounded to one automatic re-run; invalid-key errors are not retried. Marketing claims ("no captcha issues") describe the vendor service. |
| C. Code | Pass | One 111-line script: POSTs the user's keywords/language/country/count to the BrowserAct template API, polls status every 10 s for at most 300 s (bounded), fetches the task output and prints it. No eval/exec/shell, no file writes, no other endpoints; errors print the API response only. |
| D. Dependencies | Pass | Uses `requests` (not installed by the skill; the user's environment must provide it) - `installs_packages: []`. |
| E. Network (Class C) | Pass | Only `api.browseract.com` is contacted, HTTPS; www.browseract.com is a human link for getting a key. Sends only the search parameters; no telemetry. |
| F. Credentials and personal data | Pass | One user-supplied env var `BROWSERACT_API_KEY`, sent only as a Bearer header to the declared host, never written to disk/logs. Output is public business-listing data, not private personal data. |
| G. System integrity | Pass | No persistent changes outside the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | Pending | Class C - sandbox test with network monitoring still to run at sign-off. |
| Credit line | Pass | BrowserAct credited with link to the exact commit. |

## Notes

Class C (networked, one credential). The cluster target role (`services/hospitality`) did not fit; it is a lead-generation/market-research tool, so primary `sales/sdr`. Scraping is done by BrowserAct's hosted workflow, not by the skill; users remain responsible for the service's and Google's terms.

**Human sign-off:** pending (named maintainer required).
