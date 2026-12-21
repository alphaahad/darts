# Changes from the original

**Skill:** `nextflow-development`
**Original:** https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/bio-research/skills/nextflow-development @ `ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-13 | `SKILL.md`, `references/installation.md`, `scripts/check_environment.py` | Replaced `curl -s https://get.nextflow.io \| bash` and `sudo` commands with user-run prerequisites | SAFETY.md R11, R15 | Not yet |
| 2026-12-13 | `references/installation.md`, `scripts/manage_genomes.py` | Replaced unpinned `pip install awscli` / `pip install nf-core` with user-run / pinned prerequisites | SAFETY.md R11 | Not yet |
| 2026-12-13 | `scripts/utils/ncbi_utils.py` | Converted `http://` ENA URLs to `https://` | Transport security | Not yet |
| 2026-12-13 | `source.json` | Declared Class C network domains in `capabilities.network` | SAFETY.md Class C | n/a |

Each changed file also starts with a notice like:

```
Modified by Skilling, 2026-12-13: <short description>. Original: https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/bio-research/skills/nextflow-development
```
| 2026-12-21 | `SKILL.md` | Added a not-professional-advice boundary note at the top | SAFETY.md R23 | Not yet |
