# Review checklist: `rowan`

- **Skill:** Rowan (`rowan`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/rowan`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 7 (LICENSE.md (1068 B), SKILL.md (17335 B), references/access_and_pricing.md (1595 B), references/batch_and_webhooks.md (8804 B), references/end_to_end_example.md (4886 B), references/troubleshooting.md (5516 B), references/workflow_catalog.md (14541 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R11 soft (shell-pattern, `SKILL.md`:47): package install (check pinning): uv pip install "rowan-python==3.2.0" - dispositioned in the notes below; R11 soft (shell-pattern, `SKILL.md`:74): package install (check pinning): uv pip install "rowan-python==3.2.0" - dispositioned in the notes below. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `science-eng/chemical`, also `["education/researchers", "science-eng/lab"]`. Target was `engineering/backend`; computational chemistry, so science-eng/chemical.
- **Capabilities summary:** {"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["api.rowansci.com", "pypi.org"], "credentials": ["ROWAN_API_KEY"], "installs_packages": ["rowan-python==3.2.0"], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none - copied verbatim (`modified: false`)
- **Safety notes:** Class C: the workflow code contacts api.rowansci.com and installs the pinned `rowan-python==3.2.0` from pypi.org; ROWAN_API_KEY is the only credential. Documentation links (docs.rowansci.com, rowansci.com, www.rcsb.org), the PyPI project page and the placeholder webhook `example.org` are reference text, not runtime endpoints, so only api.rowansci.com and pypi.org are declared. `stjames` is a transitive dependency mentioned for locking, not installed by the skill. Soft scan findings: two `uv pip install "rowan-python==3.2.0"` hits - pinned exactly, so not R11.
- **Sandbox:** pending (sign-off prep). Second review: pending.
- **Human sign-off:** pending (named maintainer required).
