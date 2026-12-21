# Review checklist: `skill-audit`

- **Skill:** Skill Security Audit (`skill-audit`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/softspark/ai-toolkit @ `19be3110d382748e28eed7234f8886addb6f7213` (path `app/skills/skill-audit`, retrieved 2026-12-19)
- **Licence:** Apache-2.0 (`LICENSE` in the skill folder, copied verbatim); copyright: none stated in the licence file
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (11357 B), SKILL.md (7183 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/skill-audit/2026-12-19-scan.json` - 0 hard failures. R11/R15/R16 hits (lines 47-63, 98-155) are the *dangerous patterns the audit detects* (`eval(`, `os.system(`, `curl | bash`, `rm -rf ~`, `chmod 777`), quoted as table rows and rules - the skill performs none of them. It is read-only by default; `--fix` requires an explicit flag. Domains in text: www.apache.org.
- **Category (final):** primary `engineering/security`, also `engineering/code-review`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Static security scanner for skill/agent definitions. Default read-only; never auto-fixes HIGH findings. Apache-2.0 with no NOTICE file upstream.
- **Network and URLs:** www.apache.org appears only in the Apache-2.0 licence text.
- **Human sign-off:** pending (named maintainer required).
