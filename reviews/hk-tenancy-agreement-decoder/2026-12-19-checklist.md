# Review checklist: `hk-tenancy-agreement-decoder`

- **Skill:** Tenancy Agreement Decoder (Hong Kong) (`hk-tenancy-agreement-decoder`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills (path `skills/hk-tenancy-agreement-decoder`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: none. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `everyday/home`, also `['legal/everyday-legal']`. Target was `everyday/home`; kept, with everyday-legal as also (contract reading for tenants), matching the existing lease-decoder pattern.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** see `CHANGES.md` (`modified: true`): added wording on when to consult a qualified professional
- **Safety notes:** Instruction-only contract-reading aid with a not-legal-advice line and official bodies to confirm with. A line telling the user to consult a lawyer for a dispute or a large sum was added (R23). No commands.
- **Human sign-off:** pending (named maintainer required).
