# Review Checklist - `cowork-data-room-builder`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `cowork-data-room-builder`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2025 OneWave AI)
- **Content SHA-256 (upstream, from scan):** `47b888fc6cd3da424bda86f2c7237c909fc2e63e7bff2915f08781c6985bc154`
- **Files read:** LICENSE (21 lines), SKILL.md (34 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read="working-folder", write="working-folder"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** none - copied verbatim.
- **Notes:** Reads the folders the user names and writes the data-room copy and INDEX.md in the working folder; copy never move; redaction left to counsel. Frontmatter lists WebSearch but the body never uses it. Has its own not-legal-or-securities-advice boundary. Role corrected from media/journalism to business/founder.
