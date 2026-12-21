# Review checklist: `requirements-writer`

- **Skill:** Requirements Writer (`requirements-writer`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mvschwarz/openrig @ `08516bc754890bf2eb87d6ea7f3de7384303d5ed` (path `packages/daemon/specs/agents/shared/skills/pm/requirements-writer`, retrieved 2026-12-19)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright 2026 Mike Schwarz`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (10763 B) SKILL.md (4328 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/requirements-writer/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: www.apache.org.
- **Category (final):** primary `product/pm`, also: business/business-analyst.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** PM requirements workflow; reads context files and writes SPEC.md in the working folder. No commands, no network.
- **Human sign-off:** pending (named maintainer required).
