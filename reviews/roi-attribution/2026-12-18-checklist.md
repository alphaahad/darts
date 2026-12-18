# Review checklist: `roi-attribution`

- **Verdict:** Prepared - awaiting sign-off
- **Skill:** ROI Attribution (`roi-attribution`)
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `partner-built/common-room/skills/roi-attribution`, retrieved 2026-12-18)
- **Licence:** Apache-2.0 (`LICENSE` copied verbatim); copyright: no copyright line in the licence file; NOTICE: none present
- **Risk class:** C
- **Files read in full:** 2 (LICENSE, SKILL.md) — SKILL.md and every other file read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/roi-attribution/2026-12-18-scan.json` — no findings (0 hard failures). Suggested minimum class A; domains recorded in the scan were dispositioned as non-contacting references (licence text, author browser link removed where present, or status-page URLs quoted inside a plan template), not as runtime network use by the skill.
- **Category (final):** sales/revops (proposed: engineering/fde); audience ['professional', 'specialist']; level advanced; task ['analyse']
- **Capabilities summary:** executes_code=false; filesystem read="none", write="none"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Reviewer note:** Role corrected from engineering/fde. Class C: instructions call Common Room MCP connector tools (commonroom_*) over CRM/Salesforce data and can create a segment after asking the user first (Step 6). No domain or env credential is named in the skill; the service is reached through the user's configured connector. Apache-2.0, copied verbatim.
- **Modifications:** None.

Sandbox: pending (sign-off prep). Second review: pending.

Prepared as `awaiting-sign-off` (AI-assisted first pass). Approval requires the named human maintainer's sign-off.
