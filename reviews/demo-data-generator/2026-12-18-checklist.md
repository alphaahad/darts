# Review checklist: `demo-data-generator`

- **Verdict:** Prepared - awaiting sign-off
- **Skill:** Demo Data Generator (`demo-data-generator`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (path `skills/demo-data-generator`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal; NOTICE: none present
- **Risk class:** B
- **Files read in full:** 3 (LICENSE, SKILL.md, references/generator-template.mjs) — SKILL.md and every other file read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/demo-data-generator/2026-12-18-scan.json` — no findings (0 hard failures). Suggested minimum class C; domains recorded in the scan were dispositioned as non-contacting references (licence text, author browser link removed where present, or status-page URLs quoted inside a plan template), not as runtime network use by the skill.
- **Category (final):** engineering/fde (proposed: engineering/fde); audience ['professional']; level intermediate; task ['build']
- **Capabilities summary:** executes_code=["node"]; filesystem read="working-folder", write="working-folder"; network=[]; credentials=[]; installs_packages=[]; persistent_changes=false; destructive_actions=[].
- **Reviewer note:** Bundled references/generator-template.mjs read in full: Node stdlib only (node:fs/node:path), seeded PRNG, no network, no dependencies, writes JSON seed files to the chosen out folder.
- **Modifications:** Removed the author's 'Run this skill in your browser' promotional link from SKILL.md. The bundled generator template was not changed.

Sandbox: pending (sign-off prep). Second review: pending.

Prepared as `awaiting-sign-off` (AI-assisted first pass). Approval requires the named human maintainer's sign-off.
