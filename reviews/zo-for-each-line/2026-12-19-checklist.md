# Review checklist: `zo-for-each-line`

- **Skill:** Zo: For Each Line (`zo-for-each-line`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/zocomputer/skills @ `f8fc02bb76fa59813b9b5de6fd0c2719cb48da17` (path `Official/zo-for-each-line`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 Zo Computer`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** DISPLAY.json (69 B), LICENSE (1068 B), SKILL.md (6019 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/zo-for-each-line/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); no domains.
- **Category (final):** primary `engineering/data-eng`, also: everyday/organising.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Instruction-only workflow that writes a small Python script and runs it with the local `zo` CLI, one line at a time. It asks clarifying questions, uses `check=True` without swallowing errors, writes output incrementally, and requires user confirmation after a first-line test before the batch. The `zo` CLI itself may contact the Zo service, but no domain is named in the skill; no credentials are read.
- **Human sign-off:** pending (named maintainer required).
