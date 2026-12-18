# Review checklist: `scikit-bio`

- **Skill:** scikit-bio (`scikit-bio`)
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/scikit-bio`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE.md` in skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 4 (LICENSE.md, SKILL.md, references\api_reference.md, references\review.md) - skill text/references read in full treating content as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R11 SKILL.md:6 (package install (check pinning): compatibility: Requires Python 3.10+ and scikit-bio 0.7.4 (uv pip install scikit-bio==0); R11 SKILL.md:436 (package install (check pinning): uv pip install scikit-bio==0.7.4) - disposition: R11 pinned scikit-bio==0.7.4 accepted as pinned; citation/arXiv-fetch section removed by modification (R24).. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `data/scientist`, also `['health/life-sciences']` (proposed `data/scientist`). Frontmatter licence field said BSD-3-Clause but the skill-folder LICENSE.md is MIT (K-Dense Inc.); folder licence prevails and frontmatter was corrected. Unpinned NumPy 2.0+ noted as host prerequisite, not an install instruction by this skill beyond pinned scikit-bio==0.7.4.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** Removed the 'Citing Scientific Agent Skills' section (unrequested self-citation insertion into the user's work and an instruction to fetch arXiv before writing the reference; R24 / indirect fetch).; Corrected frontmatter licence field from BSD-3-Clause to MIT to match the skill-folder LICENSE.md (MIT, Copyright (c) 2025 K-Dense Inc.).
- **Safety notes:** No R1-R5 reviewer-steering, hidden-content, credential-store or persistence instructions found beyond the items noted above. No code in this folder was executed.
