# Review checklist: `schedule-quantity-reconcile`

- **Skill:** Schedule Quantity Reconciliation (`schedule-quantity-reconcile`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/alpacalabsllc/skills-for-architects @ `e5a99cb0ed3b8e8e9720698b923be6c08a78f7e3` (path `skills/schedule-quantity-reconcile`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 Alpaca Labs, LLC`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1073 B), SKILL.md (4636 B), host-contract.json (1085 B), README.md (311 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/schedule-quantity-reconcile/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); no domains.
- **Category (final):** primary `built/construction`, also: business/project-management, data/spreadsheets.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Instruction-only reconciliation procedure: it preserves source hashes and locators, refuses fuzzy matching, treats unknown as null rather than zero, keeps competing values instead of merging them, and only saves an authorized derived report without changing originals. It references host docs outside the skill folder (`../../docs/...`) that are not included - a usability limitation, not a safety issue. No network, credentials or destructive steps.
- **Human sign-off:** pending (named maintainer required).
