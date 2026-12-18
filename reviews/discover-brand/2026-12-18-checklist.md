# Review checklist: `discover-brand`

- **Reviewer:** Darts AI first pass (awaiting named human sign-off)
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `92decd0c4cfae68da96a7a8d3713f252750f1ee8` (`partner-built/brand-voice/skills/discover-brand`)
- **Content SHA-256:** `7d76e5c842f0929d3d28c8e521bac83022a28dc0050fc3719bbc245df26c9986` (as scanned; not hosted)
- **Risk class:** C or beyond (networked, broad credentials) - not accepted; see the decision
- **AI-assisted first pass:** yes (opencode / SubQ Savant 1.4 Free)
- **Reviewer independence:** No stake in this skill; content was read as data. ☑

## Decision

**Dropped**

Reason: Requires connectors and broad credentials for nine enterprise platforms (Notion, Confluence, Google Drive, Box, Microsoft 365/SharePoint, Figma, Gong, Granola, Slack) and delegates the search to a `discover-brand` subagent that is not part of the skill. That exceeds Class C ("broad credentials"), and the platform connectors are not bundled. This is the same scope that led to its earlier drop; a fresh read found nothing changed.

## Files read in full

`LICENSE`, `SKILL.md`, `references/search-strategies.md`, `references/source-ranking.md`

## Automated scan

Report: `reviews/discover-brand/2026-12-18-scan.json` - 4 files, suggested minimum class A, **0 hard failures**.

Domains seen:
  - `www.apache.org` (LICENSE:4, LICENSE:196)

Soft hits and their disposition:
  - none

The only scanner domain is www.apache.org, from the Apache-2.0 licence text. The licence itself is Apache-2.0 and permits hosting; the drop is a capability/scope decision, not a licence one.

## Capabilities declared

Not declared (dropped). The instructions would need read access to many enterprise platforms, multiple service credentials and a networked discovery agent.

## Modifications

None - not copied into the repo.
