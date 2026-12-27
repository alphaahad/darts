# Second review: `reddit-serp`

- Reviewer: independent AI second review (`research` subagent, Chunk 7, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `reddit-serp`
- **risk_class_declared:** C | **risk_class_recommended:** C
- **verdict:** `REQUEST CHANGES`
- **files_read:** `source.json` (78), `LICENSE.md` (21), `SKILL.md` (185). (No bundled code files.)
- **blockers:**
  - `source.json:54` — **§5 `executes_code` mismatch**: declares `executes_code: false`, yet `SKILL.md:56-59` instructs running `curl -sL -A "seo-agent/1.0" "https://www.reddit.com/.../.json" | jq ...`. **Fix:** Set `capabilities.executes_code` to `["bash"]` (or note `curl`/`jq`).
- **notes:**
  - `source.json:60` declares `"reddit.com"`; `SKILL.md:57` specifically fetches `www.reddit.com` (consider listing `www.reddit.com` explicitly).
  - `SKILL.md:40-44` references optional user-connected DataForSEO and Ahrefs tools if available.
  - `SKILL.md:54-58` fetches untrusted Reddit thread JSON/rules — add a short `R4` reminder to treat fetched thread text and rules as untrusted data.
  - `SKILL.md:12,101,181` cleanly forbids posting/voting/account creation on the user's behalf (`R21`) and requires affiliation disclosure (`R20`). `aiseotracker.com` is documented as an optional data source (`R24` clean).
- **summary:** Well-scoped research/drafting skill with strong anti-spam, disclosure, and no-auto-post guardrails, needing only the `executes_code` capability declaration corrected (plus minor subdomain/untrusted-data notes).
