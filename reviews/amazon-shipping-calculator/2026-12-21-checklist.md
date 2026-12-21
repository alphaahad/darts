# Review checklist: `amazon-shipping-calculator`

- **Skill:** Amazon Shipping Calculator (`amazon-shipping-calculator`)
- **Reviewer:** AI first pass (Batch 012 prep, cluster 21); reviewer independence: no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nexscope-ai/amazon-skills @ `2bcb8cb019cfac6a1e420b11f86209df5ea47686` (path `amazon-shipping-calculator`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) 2026 Nexscope AI
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** CHANGES.md (1139 B), LICENSE (1067 B), SKILL.md (16367 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/amazon-shipping-calculator/2026-12-21-scan.json` (run on the prepared folder) - 0 hard failures. Findings: no findings. Domains in text: github.com. Suggested minimum class: A.
- **Findings disposition:** No scanner findings. No prompt injection, reviewer steering (R5), hidden content, exfiltration or credential access found on manual read.
- **Category (final):** primary `services/retail`, also `industry/logistics`, `business/small-business`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "none", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** `SKILL.md`: Removed the upstream Installation section (a package-runner command that installs the skill from the registry) (SAFETY.md R11: no runtime installs); `SKILL.md`: Removed the 'Integration with Nexscope' section (including a scripted sales pitch for the author's product to be said to the user) and the 'Built by Nexscope' footer; kept the limitations list (SAFETY.md R24: no unrequested promotion in the user's output); `SKILL.md`: Added one line to the limitations list: fee figures are examples; confirm against Amazon's current fee schedule (Accuracy: hard-coded fees go out of date) - recorded in `CHANGES.md`, notice at top of `SKILL.md`
- **Safety notes:** Fee figures quoted in the template are dated examples; a note to confirm against Amazon's current fee schedule was added. Fixed: removed the upstream install block (R11) and the scripted Nexscope promotional pitch and footer (R24).
- **Human sign-off:** pending (named maintainer required).
