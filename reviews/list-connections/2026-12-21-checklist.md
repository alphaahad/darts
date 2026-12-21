# Review checklist: `list-connections`

- **Skill:** List Power Platform Connections (`list-connections`)
- **Reviewer:** AI first pass (Batch 012 prep, cluster 21); reviewer independence: no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/microsoft/power-platform-skills @ `e1c512b27131796598777f50a5c66b3407ac1093` (path `plugins/code-apps/skills/list-connections`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) Microsoft Corporation.
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** CHANGES.md (721 B), LICENSE (1141 B), SKILL.md (3389 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/list-connections/2026-12-21-scan.json` (run on the prepared folder) - 0 hard failures. Findings: no findings. Domains in text: github.com, make.powerapps.com. Suggested minimum class: A.
- **Findings disposition:** No scanner findings. No prompt injection, reviewer steering (R5), hidden content, exfiltration or credential access found on manual read.
- **Category (final):** primary `engineering/fullstack`, also `business/operations`.
- **Capabilities summary:** {"executes_code": ["pa (Power Apps CLI, user-installed)"], "filesystem": {"read": "working-folder", "write": "none"}, "network": ["make.powerapps.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** `SKILL.md`: Replaced links to ../../shared/shared-instructions.md, ../../shared/connector-reference.md (twice) and ../../shared/cli-binary.md with plain text (SAFETY.md R9: no references to files outside the skill folder) - recorded in `CHANGES.md`, notice at top of `SKILL.md`
- **Safety notes:** Runs the user's own Power Apps CLI, which signs in (browser) and talks to Power Platform, so the skill is placed in Class C (networked) with `make.powerapps.com` declared; no credentials are read by the skill itself and no packages are installed. Creating a connection is gated on user confirmation. Dangling links to `../../shared/*.md` files (outside this skill) were replaced with plain text (R9).
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
