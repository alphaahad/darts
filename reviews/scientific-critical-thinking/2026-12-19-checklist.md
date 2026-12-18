# Review checklist: `scientific-critical-thinking`

- **Skill:** Scientific Critical Thinking (`scientific-critical-thinking`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills (path `skills/scientific-critical-thinking`, commit `157fc7be3a4b6784821be0b58fa19d69b26990e0`, retrieved 2026-12-19)
- **Provenance:** upstream repository not archived and not an impersonating fork (checked with the GitHub API on 2026-12-19).
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** A (instructions only; no bundled code)
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 10 (LICENSE.md, SKILL.md, references/*.md x8) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings: none. 0 hard failures. URLs: citation links in the reference files (Cochrane, GRADE, EQUATOR, arXiv, Springer, FDA, WMA and others) plus openrouter.ai named only in the optional figure path delegated to the separate scientific-schematics skill; nothing is contacted or fetched by this skill. Scan copied to `2026-12-19-scan.json`.
- **Category (final):** primary `education/researchers`, also ["data/statistics", "health/life-sciences"]. Target was industry/quality; corrected to education/researchers (the skill appraises research methodology and evidence, not industrial quality), with data/statistics and health/life-sciences as also.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Instruction-only appraisal workflow in Markdown; no scripts, no SDK calls, nothing executed. The only command named is optional and belongs to a separate skill; the skill itself contacts nothing and reads no credentials (the optional figure path in that other skill would use a user-supplied OPENROUTER_API_KEY). It repeatedly separates evidence from interpretation, says it is not patient-specific advice, and its reference notes that clinical or policy decisions need the applicable professional process.
- **Human sign-off:** pending (named maintainer required).
