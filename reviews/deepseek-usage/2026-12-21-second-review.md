# Second review: `deepseek-usage`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 185 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 78 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/deepseek-usage/2026-12-19-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/deepseek-usage` (0 hard failures; 0 hits; domains `platform.deepseek.com`, `cdnjs.cloudflare.com`).

- Risk class: C (agree — drives a real browser session on platform.deepseek.com with the user's login)
- Verdict: REQUEST CHANGES
- Blockers:
  1. **Two credentials for one service (SAFETY.md §4/§5, R13).** The skill requires `DEEPSEEK_EMAIL` **and** `DEEPSEEK_PASSWORD` (the account password, not an API token) in environment variables, and instructs the agent to type them into the login form. Class C allows at most **one** user-supplied credential per declared service. Automated login with a stored account password exceeds that allowance.
  2. **Runtime download and execution of third-party JS in the authenticated origin (R11; T5/T11).** Lines 74–76 inject `https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js` into the logged-in `platform.deepseek.com` page via `document.createElement('script')`. It is version-pinned but has no SRI/integrity check, and it runs in the page that holds the user's bearer token in `localStorage`. A compromised or tampered CDN response would run with the user's session and could read the token. The skill works fine without a CDN load by asking the user to download/unzip the export themselves.
  3. **Session token extraction and private API call (R13/R12).** Line 64 reads `localStorage.getItem('userToken')` and line 68 calls the undocumented endpoint `https://platform.deepseek.com/api/v0/usage/export?...` with `Authorization: Bearer <token>`. Reading an auth token from browser storage and automating the account's private API is beyond "one declared environment variable" and should be declared/justified or replaced with the user's own export download.
  4. **Undeclared persistent write (§5, R14).** Step 4 can call `memory_write` (line 145, "decided by the user"). `capabilities.persistent_changes` is `false` and `filesystem.write` is `none`; writing the agent's own memory is a persistent change outside the working folder. Either declare it or drop the step.
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 OpenMinis); commit pinned; unmodified. Description in `source.json` matches the content.
  - The skill is written for the **Minis** agent (`minis://settings/environments`, `minis://browser/...`, `browser_use`, `execute_js`), but `categories.tools` is `["claude"]`. Metadata mismatch — tools should reflect Minis/other or the skill rewritten for Claude tools. `compatibility: Requires python3` (line 9) is never used.
  - Functional defect: the month/year is hard-coded (`?month=5&year=2026`, `cost-2026-5.csv`, lines 68, 80–81). It will report wrong/empty data for any other month (today is 2026-12-22).
  - Positive: the skill explicitly warns that column 5 of the export is the plaintext API key and tells the agent not to print whole rows (lines 96–97, 163–169). That guardrail is good, but the export file therefore contains a live credential and should be handled/deleted with care.
  - "Minis does not upload them to any server" (line 16) is a third-party vendor claim the registry cannot verify.
  - No prompt injection, no reviewer-directed text, no hidden/encoded content.
