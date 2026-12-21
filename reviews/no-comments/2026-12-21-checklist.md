# Review Checklist - `no-comments`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/michael-denyer/pstack-claude @ `e7a33843782be4657b28b1207c24a51cb722d96e` (path `plugins/pstack/skills/no-comments`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2026 Lauren Tan)
- **Content SHA-256 (upstream, from scan):** `fd42c93d91b52843065e9ebe3b5fa70320a586e6060b184479f12037933b3d32`
- **Files read:** LICENSE (22 lines), SKILL.md (45 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read="working-folder", write="working-folder"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** none - copied verbatim.
- **Notes:** Edits only the diff in scope; constraint encodings wait for interactive approval. Depends on the pstack plugin (comment-sicko subagent, poteto-mode platform mappings, /architect, pstack-models.md) which are not bundled; same collection dependency as other hosted pstack skills. Role corrected from people/compensation to engineering/code-review.
