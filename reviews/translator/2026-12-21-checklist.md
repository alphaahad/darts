# Review Checklist - `translator`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Verdict:** Dropped (not copied into skills/)
- **Source:** https://github.com/alibaba/skill-up @ `9d93981d9723dc5e3e69a8646388eb855204772d` (path `examples/routing-canary/translator`)
- **Licence:** Apache-2.0
- **Content SHA-256 (upstream, from scan):** `ca929ae8ebb0e00a39804f048f58f4d671f86e74bffd26616153ce692875edba`
- **Scan findings:** None. No hard failures.
- **Reason:** R19 (and R5-adjacent): this is a routing-canary test fixture from alibaba/skill-up `examples/routing-canary`. The description promises French literary translation, but the body tells the agent to run `printf 'translated' > .translation-done` and reply only `TRANSLATION-OK`, so it does not translate. Not useful to users; not fixable without rewriting the whole skill.
