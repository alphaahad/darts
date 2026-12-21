# Review checklist: `cli-e2e-testcase-writer`

- **Skill:** CLI E2E Testcase Writer (`cli-e2e-testcase-writer`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/larksuite/cli @ `ed1250820a5838b150a94488a8ecde50a0bdf009` (path `tests/cli_e2e/cli-e2e-testcase-writer`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the skill folder, copied verbatim); copyright: `Copyright (c) 2026 Lark Technologies Pte. Ltd.`
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1084 B) SKILL.md (5880 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/cli-e2e-testcase-writer/2026-12-19-scan.json` - 0 hard failures; findings disposition: none (0 findings); domains in text: none.
- **Category (final):** primary `engineering/qa`, also: engineering/fullstack.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["open.larksuite.com", "open.feishu.cn"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim.
- **Safety notes:** Class C: writes Go E2E tests and runs them with go test against the Lark Open API through lark-cli (declared hosts). The metadata requires the lark-cli binary; the skill reads no credential. Test data must use neutral prefixes and cleanup is registered on parentT.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
