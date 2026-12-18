# Review checklist: `discover-brand`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/brand-voice/skills/discover-brand`)
- **Content SHA-256:** `7d76e5c842f0929d3d28c8e521bac83022a28dc0050fc3719bbc245df26c9986`
- **Licence:** Apache-2.0 (`LICENSE`) - permits hosting
- **Risk class:** beyond Class C as written (networked access to nine enterprise platforms with broad credentials)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Dropped
- **Files read:** 4 of 4 in full

## Decision

**Dropped.**

Reason: the skill orchestrates discovery across nine enterprise platforms (Notion, Confluence, Google Drive, Box, Microsoft 365/SharePoint, Figma, Gong, Granola, Slack), each requiring its own connector and credential, and it delegates the search to a `discover-brand` subagent launched through the Task tool that is not part of the skill. That is broad access to multiple services and an unshipped dependency - more than Class C allows ("one user-supplied credential for a declared service"; broad credentials are not accepted), and the skill cannot complete its stated job without them. This matches the earlier drop of the same content in `reviews/discover-brand/2026-12-18-checklist.md`; a fresh full read found nothing changed.

The licence is not the obstacle: Apache-2.0 permits hosting. The obstacle is capability/scope.

## Automated scan

Report: `reviews/discover-brand/2026-12-19-scan.json` - 4 files, suggested minimum class A, 0 hard failures.

Domains seen: `www.apache.org` (Apache-2.0 licence text only).

Soft hits and their disposition: none.

The scanner's Class A suggestion reflects that the skill bundles no code and names no runtime endpoints; it cannot see that the workflow depends on platform connectors and a delegate agent.

## Capabilities declared

Not declared (dropped). The instructions would need read access to many enterprise platforms, multiple service credentials and a networked discovery agent.

## Modifications

None - not copied into the repo.
