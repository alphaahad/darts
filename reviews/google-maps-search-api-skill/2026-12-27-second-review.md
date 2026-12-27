# Second review: `google-maps-search-api-skill`

- Reviewer: independent AI second review (`research` subagent, Chunk 4, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `google-maps-search-api-skill`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (77), `CHANGES.md` (9), `LICENSE` (21, MIT), `SKILL.md` (96), `scripts/google_maps_search_api.py` (113)
- **blockers:**
  - `scripts/google_maps_search_api.py:4` vs `source.json:63` (`SAFETY.md` §5, `R11`): imports third-party package `requests` while `installs_packages` is `[]`. Fix: declare pinned `requests==<version>` in `source.json` or switch the script to stdlib `urllib.request`.
  - `SKILL.md:20` and `scripts/google_maps_search_api.py:103` (`R13` hygiene): tells the agent to ask the user to provide the API key (`"Provide it to me"`). Fix: instruct the user only to set `BROWSERACT_API_KEY` in their environment, never paste it into chat.
  - `SKILL.md:3,47,81` & `scripts/google_maps_search_api.py:109` (`R21` / `T14`): triggers proactively (`"proactively apply"`), defaults `max_dates` to `100` with no integer validation/cap, and instructs `"automatically try to re-execute the script once"` on failures against a likely credit-billed third-party API without user confirmation. Fix: require user confirmation before running/retrying paid workflow calls and validate `max_dates` as a bounded positive integer.
- **notes:**
  - `scripts/google_maps_search_api.py:15`: relies on opaque remote workflow `TEMPLATE_ID = "77805072070738748"` hosted on BrowserAct (server-side logic cannot be reviewed).
  - `scripts/google_maps_search_api.py:54,77`: interpolates `task_id` into query string instead of using `params={"task_id": task_id}`.
  - `scripts/google_maps_search_api.py:91`: stale comment says CLI key takes priority, though line 92 safely reads only `os.getenv("BROWSERACT_API_KEY")`.
- **summary:** Functional fix to polling loop is clean, but `requests` is undeclared/unpinned, the skill encourages pasting API keys into chat, and paid API runs/retries lack confirmation and input bounds.
