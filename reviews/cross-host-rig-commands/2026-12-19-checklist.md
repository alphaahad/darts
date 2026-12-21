# Review checklist: `cross-host-rig-commands`

- **Skill:** Cross-Host Rig Commands (`cross-host-rig-commands`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mvschwarz/openrig @ `08516bc754890bf2eb87d6ea7f3de7384303d5ed` (path `packages/daemon/specs/agents/shared/skills/core/cross-host-rig-commands`, retrieved 2026-12-19)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim; no `NOTICE` file present); copyright line in the licence: `Copyright 2026 Mike Schwarz`
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (10763 B), SKILL.md (6540 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/cross-host-rig-commands/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: remote-dev.example (example registry entry only), www.apache.org (licence URL).
- **Category (final):** primary `engineering/devops`, also: none.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": ["REMOTE_RIG_TOKEN"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Instruction-only operator guide for the OpenRig `rig` CLI. Remote hosts are user-registered (SSH or HTTP) and no fixed outside service or domain is contacted by the skill itself; `REMOTE_RIG_TOKEN` appears only as an example `bearer_env` name and the guide warns to keep tokens out of seat environments. It stresses verifying delivery rather than trusting exit codes. Registry edits are described as scoped CLI operations performed by the user's tool, not by the skill's own code.
- **Human sign-off:** pending (named maintainer required).
