# Review checklist: `scribe`

- **Skill:** Scribe (`scribe`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/scribe`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated in the licence file
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 12 (LICENSE (11607 B), RUNBOOK.md (4312 B), SKILL.md (5940 B), concepts/auth-and-processing-modes.md (3235 B), examples/batch-webhook-pipeline.md (1593 B), examples/fast-mode-node.md (1844 B), references/api-reference.md (2688 B), references/environment-variables.md (1577 B), references/samples-validation.md (2073 B), references/versioning-and-drift.md (2084 B), scenarios/high-level-scenarios.md (3130 B), troubleshooting/common-drift-and-breaks.md (4743 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: no findings. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `engineering/devops`, also `["engineering/backend"]`. Matches the proposed role.
- **Capabilities summary:** {"executes_code": ["node", "bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["api.zoom.us"], "credentials": ["ZOOM_API_KEY", "ZOOM_API_SECRET", "AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY", "AWS_SESSION_TOKEN", "WEBHOOK_SECRET"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Replaced dangling sibling-skill links with plain text (R9) in `SKILL.md` - `modified: true`, see `CHANGES.md`.
- **Safety notes:** Class C: only api.zoom.us is contacted by the recipes; developers.zoom.us, github.com, example.com and www.apache.org are documentation/sample/licence links, not runtime endpoints. Credentials: the Zoom Build-platform key pair is required; the AWS trio is for the user's own S3 in optional batch mode and WEBHOOK_SECRET for the user's own receiver. Example dependencies (express, multer, jsrsasign) carry no versions and are illustrative snippets, not install instructions - operators must pin them in their own project. The Apache-2.0 LICENSE is copied verbatim, including a short non-licence fragment appended upstream after the terms. No NOTICE file was present.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
