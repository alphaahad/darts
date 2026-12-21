# Review Checklist - `fact-check-workflow`

- **Date:** 2026-12-21
- **Reviewer (first pass):** AI first pass (opencode prep agent, cluster 17)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/jamditis/claude-skills-journalism @ `a3571988d7be4e9d70e677006e313e72fe4e8328` (path `journalism-core/skills/fact-check-workflow`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2025 Joe Amditis)
- **Content SHA-256 (upstream, from scan):** `4c226b68abdfc37b6cb221ae81c6ac6a05fdc6732211ffa44dd8df74bba66296`
- **Files read:** agents/openai.yaml (3 lines), LICENSE (21 lines), SKILL.md (431 lines) - every file read in full
- **Scan findings:** None. No hard failures.
- **Capabilities:** executes_code=false; filesystem read="working-folder", write="working-folder"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[]
- **Modifications:** none - copied verbatim.
- **Notes:** Instructions and templates only. Contains an `<!-- untrusted-content-contract:v1 -->` HTML comment that is a version marker, not a hidden instruction; the section after it tells the agent to treat retrieved content as data. Source-contact email is a template for the user to send, not sent by the agent. agents/openai.yaml is display metadata only.
