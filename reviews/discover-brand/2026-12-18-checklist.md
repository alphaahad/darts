# Review checklist: `discover-brand`

- **Skill:** Discover Brand (`discover-brand`)
- **Source:** https://github.com/anthropics/knowledge-work-plugins - path `partner-built/brand-voice/skills/discover-brand` @ `8c4d3998a134409430a7596fff7167de6260ed16` (retrieved 2026-12-18)
- **Licence:** Apache-2.0 (`LICENSE` in folder) - the licence itself would allow hosting; dropped on capability grounds below, not licence.
- **Risk class assessed:** would exceed Class C (broad credentials / open-ended network access); no code in the folder (scan suggested_min_class=A on text alone, which understates the connector behaviour).
- **Verdict:** DROPPED - Open-ended discovery across up to nine enterprise platforms (Notion, Confluence, Google Drive, Box, Microsoft 365, Figma, Gong, Granola, Slack) through user connectors, plus a `discover-brand` agent that is not included in the folder. Multiple platform credentials and open-ended network access exceed what Class C allows (SAFETY.md section 4), and the workflow cannot run standalone without the missing agent. The licence (Apache-2.0) would allow hosting; the drop is on capability grounds.
- **Reviewer:** AI-assisted first pass (batch 007, cluster 6, 2026-12-18); content read as untrusted data.
- **Files read in full:** 4 - LICENSE, references/search-strategies.md, references/source-ranking.md, SKILL.md
- **Automated scan:** the intake scan for this skill (batch 007) at intake: hard_failures=0, findings=[], domains={"www.apache.org": ["LICENSE:4", "LICENSE:196"]}. No scan report copied here because the skill is not prepared or hosted.
- **Category proposed:** `marketing/brand` - not assigned (dropped).
- **Capabilities:** cannot be honestly declared within the schema's Class C limits: network is open-ended across nine named enterprise platforms via user connectors, and filesystem writes depend on missing agents/process outside the folder.
- **Modifications:** none - the folder was not copied into `skills/`.
- **Notes:** No malicious instruction was found on full read; the issue is undeclared/broad capability breadth and a missing-agent dependency. Revisit only if a narrowed, self-contained version with exact domains can be reviewed.
