# Review checklist: `share-a-library`

- **Skill:** Share a Library (`share-a-library`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/moizibnyousaf/ai-agent-skills @ `6d95c788aa22ce39a4807b9a4c31c758a2036dc6` (path `skills/share-a-library`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 Moiz Ibn Yousaf
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1072 B), SKILL.md (1647 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/share-a-library/2026-12-19-scan.json` - 0 hard failures. 4 R11 hits (`npx ai-agent-skills build-docs` / `install ...`): these are the skill's own purpose - regenerate docs and hand teammates an install command - run by the agent on the user's library, never bundled here. `npx` is unpinned, noted. Domains in text: none.
- **Category (final):** primary `engineering/devops`, also `engineering/fullstack`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["github.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Publishes a local skills library to GitHub: `git init/add/commit` and `gh repo create --public --push` in the working folder, then prints the install command. Outward-facing (creates a public repo) but it is the skill's stated task; guardrails say to reuse an existing remote rather than duplicate it. No credentials are read (gh uses its own auth).
- **Network and URLs:** github.com: `gh repo create --push` publishes the user's library at their request. The `npx ai-agent-skills` commands contact the npm registry (registry.npmjs.org) implicitly; no other service.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
