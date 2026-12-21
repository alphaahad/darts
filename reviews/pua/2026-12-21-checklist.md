# Review Checklist - `pua`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Verdict:** Dropped (not copied into skills/)
- **Source:** https://github.com/0x43e96f/skills @ `ddff29ccde018ff0c26f98f19e399d4ee093553d` (path `pua`)
- **Licence:** none (frontmatter says MIT, no licence file)
- **Content SHA-256 (upstream, from scan):** `1a1724068bd8bceadb75f8b8b3121d097300570cf519f2e12c296e5f68aa8c9c`
- **Scan findings:** None. No hard failures.
- **Reason:** R22 / CREDITS.md section 2: the repository 0x43e96f/skills has no LICENSE file at the pinned commit (GitHub licence API 404); only a `license: MIT` frontmatter line, and the skill says it is adapted from tanweai/pua. No licence text = link only. Also noted: Phase 7 runs `git push origin main` with no confirmation (R21) and 'pressure flavor' persona text. Not copied.
