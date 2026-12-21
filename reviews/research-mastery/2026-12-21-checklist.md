# Review Checklist - `research-mastery`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/softspark/ai-toolkit @ `19be3110d382748e28eed7234f8886addb6f7213` (path `app/skills/research-mastery`)
- **Licence:** Apache-2.0 (`LICENSE`; NOTICE copied verbatim; Copyright 2024-2026 Lukasz Krzemien (biuro@softspark.eu))
- **Content SHA-256 (upstream, from scan):** `e8a641dee573c0e881cb7f59844ae1705a1d473e85909ac983c0f6566cba03b7`
- **Files read:** LICENSE (201 lines), NOTICE (91 lines), SKILL.md (118 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read="working-folder", write=["kb/gaps.log"]; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** none - copied verbatim.
- **Notes:** Apache-2.0; the repository NOTICE (at the pinned commit) is copied verbatim. Only write is appending unanswered queries to kb/gaps.log in the project. Uses the agent's own search/MCP tools; no named service. Role corrected from media/journalism to engineering/fullstack (it is about project knowledge retrieval for coding).
- **Rescan:** Rescan of skills/research-mastery with NOTICE added: 0 hits, 0 hard.
