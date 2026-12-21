# Review checklist: `nw-diverge`

- **Skill:** nWave Diverge (`nw-diverge`)
- **Reviewer:** AI first pass (Batch 012 prep, cluster 21); reviewer independence: no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nwave-ai/nwave @ `1b94bacdc998051679bfb1b26d44f5298be0b7cf` (path `nWave/skills/nw-diverge`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) 2026 Alessandro Di Gioia & Michele Brissoni
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1095 B), SKILL.md (4215 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/nw-diverge/2026-12-21-scan.json` (run on the prepared folder) - 0 hard failures. Findings: no findings. Domains in text: none. Suggested minimum class: A.
- **Findings disposition:** No scanner findings. No prompt injection, reviewer steering (R5), hidden content, exfiltration or credential access found on manual read.
- **Category (final):** primary `product/pm`, also `product/design`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Needs the nWave framework (the `nwdes` CLI and the nw-diverger / nw-researcher agents), like the approved `nw-document` precedent; writes only product documents through that CLI. No bundled code, no network, nothing hidden.
- **Human sign-off:** pending (named maintainer required).
