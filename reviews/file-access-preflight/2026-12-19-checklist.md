# Review checklist: `file-access-preflight`

- **Skill:** File Access Preflight (`file-access-preflight`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills (path `skills/file-access-preflight`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: Copyright (c) 2026 Mohit Aggarwal
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 2 (LICENSE, SKILL.md) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; 8 non-hard findings (R13 credential-path, R16 recursive-delete), explained: the skill's own defensive guidance names .env files, SSH/cloud keys and rm -rf as things to guard against - nothing is read, deleted or executed. The scan's domain (mohitagw15856.github.io) was the author's browser link, removed in this copy. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `engineering/security`, also `['engineering/devops']`. Target was `everyday/home`; corrected to `engineering/security` (agent permission scoping), with devops as also.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** see `CHANGES.md` (`modified: true`): removed the author's "Run this skill in your browser" promotional line and replaced links to files outside this skill folder with plain text
- **Safety notes:** Instruction-only guidance for scoping an agent's file access. The scanner's .env/SSH-key/rm -rf hits are the skill's own examples of what to guard against, not instructions to read or delete anything. Links to sibling skills outside the folder were replaced with plain text, and the browser link removed, in this copy.
- **Human sign-off:** pending (named maintainer required).
