# Review checklist: `dependency-audit`

- **Skill:** Dependency Audit (`dependency-audit`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills (path `skills/dependency-audit`, commit `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A (instructions only; no bundled code)
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings: R11 line 196: package install (check pinning): npm install [package]@[target-version]; R11 line 200: package install (check pinning): pip install --upgrade [package]==[target-version]; R11 line 260: package install (check pinning): pip install pip-audit; R11 line 295: npx runs a package from the registry: npx license-checker --onlyAllow 'MIT;Apache-2.0;BSD-2-Clause;BSD-3-Clause;ISC' \; R11 line 299: package install (check pinning): pip install pip-licenses. URLs: one footer link to the author's site (mohitagw15856.github.io) - a link, not a request. 5 R11 hits, all explained below. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `engineering/security`, also ["engineering/devops", "engineering/backend"]. Target was legal/compliance; corrected to engineering/security (dependency and supply-chain audit), with engineering/devops as also.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Instruction-only audit report writer. The five R11 scanner hits are example install commands inside the report template handed to the team (npm install [package]@[version], pip install pip-audit, pip install pip-licenses, npx license-checker), not actions this skill performs; the skill executes nothing. No network or credentials for the skill itself.
- **Human sign-off:** pending (named maintainer required).
