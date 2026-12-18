# Review checklist: `watchlist`

- **Verdict:** Prepared - awaiting sign-off
- **Skill:** Watchlist (`watchlist`)
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `partner-built/common-room/skills/watchlist`, retrieved 2026-12-18)
- **Licence:** Apache-2.0 (`LICENSE` copied verbatim); copyright: no copyright line in the licence file; NOTICE: none present
- **Risk class:** C
- **Files read in full:** 2 (LICENSE, SKILL.md) - every file read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/watchlist/2026-12-18-scan.json` - no findings (0 hard failures). Suggested minimum class A; the only domain recorded (www.apache.org) appears in the licence text, so it is not runtime network use; the skill reaches Common Room through the user's MCP connector and names no domain.
- **Category (final):** sales/ae (proposed: people/recruiting); audience ['professional']; level intermediate; task ['analyse', 'organise']
- **Capabilities summary:** executes_code=false; filesystem read="none", write="none"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=["Update or create contacts, companies and segments in Common Room (explicit approval required)"].
- **Reviewer note:** Class C: instructions call Common Room and Prospector MCP tools (commonroom_*) through the user's configured connector; Step 4 writes records and segments only after the seller approves what will be written. No domain or environment credential is named in the skill. Apache-2.0 copied verbatim; the upstream LICENSE carries a non-standard appended fragment after the Apache text (identical file already hosted for contact-actions) - the Apache-2.0 grant is intact, flagged upstream.
- **Modifications:** None.

Sandbox: pending (sign-off prep). Second review: pending.

Prepared as `awaiting-sign-off` (AI-assisted first pass). Approval requires the named human maintainer's sign-off.
