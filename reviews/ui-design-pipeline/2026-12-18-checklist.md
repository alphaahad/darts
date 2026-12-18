# Review checklist: `ui-design-pipeline`

- **Skill:** UI Design Pipeline (`ui-design-pipeline`)
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `fde8f72d31074d351e18219c01d1b7ff59ed7878` (path `skills/ui-design-pipeline`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE` in skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - skill text/references read in full treating content as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R11 SKILL.md:62 (npx runs a package from the registry: | 1. Direction | `frontend-design` | `npx skills add https://github.com/anthropics); R11 SKILL.md:64 (npx runs a package from the registry: | 3. Motion | `emil-design-eng` | `npx skills@latest add emilkowalski/skills` | `e); R11 SKILL.md:65 (npx runs a package from the registry: | 4. Critique | `impeccable` | `npx impeccable install` then `/impeccable init` | ); R11 SKILL.md:66 (package install (check pinning): | 5. Verification | `playwright-cli` | `npm install -g @playwright/cli@latest` then `pl) - disposition: FIXED by modification (unpinned @latest/registry installs replaced with pinned, user-confirmed wording; agent must not install itself).. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `product/design`, also `['design/motion', 'engineering/frontend']` (proposed `design/motion`). Proposed design/motion corrected to product/design. Scan R11 findings fixed: unpinned install commands (@latest / registry runs) replaced with user-confirmed pinned-install wording. Step 0 detection reads skill-install locations ($HOME/.claude/skills etc.) read-only to report presence; declared here as noted limitation, no writes there.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Replaced unpinned install commands (npx skills@latest, npm install -g @playwright/cli@latest, bare npx registry runs; scan R11 findings) with pinned-version, user-confirmed installation wording, and stated the agent must not install anything itself.
- **Safety notes:** No R1-R5 reviewer-steering, hidden-content, credential-store or persistence instructions found beyond the items noted above. No code in this folder was executed.
