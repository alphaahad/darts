# Review checklist: `pytdc`

- **Skill:** PyTDC (Therapeutics Data Commons) (`pytdc`)
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/pytdc`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE.md` in skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 12 (LICENSE.md, SKILL.md, references/datasets.md, references/oracles.md, references/sources.md, references/utilities.md, scripts/_common.py, scripts/benchmark_evaluation.py, scripts/cache_audit.py, scripts/discover_metadata.py, scripts/load_and_split_data.py, scripts/molecular_generation.py) - all read in full treating content as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; 3 soft findings, all R11 shell-pattern "package install (check pinning)". Disposition: **pass**. `SKILL.md:47` and `SKILL.md:49` install `setuptools==80.9.0` and `PyTDC==1.1.15` - exact pins, dry run first; `scripts/_common.py:125` is an error-message string quoting that same pinned command, not an install. No unpinned install, no `curl | sh`. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `health/life-sciences`, also `["data/scientist", "engineering/ml-ai"]` (proposed `engineering/fde` - corrected: this is therapeutic ML dataset/benchmark work, not customer integration).
- **Capabilities summary:** `{"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["dataverse.harvard.edu", "pypi.org"], "credentials": [], "installs_packages": ["setuptools==80.9.0", "PyTDC==1.1.15"], "persistent_changes": false, "destructive_actions": []}`
- **Network justification:** `dataverse.harvard.edu` - the core public HTTPS GET (no API key, no request body) that PyTDC loaders use to fetch dataset, benchmark-group and oracle-checkpoint files, which is the skill's stated purpose; `pypi.org` - the pinned package install. Other domains in the references (`tdcommons.ai`, `doi.org`, `arxiv.org`, `github.com`, `tdc.readthedocs.io`, etc.) are documentation and citation links, not contacted by the skill.
- **Code notes:** all six scripts are plan-first: lazy optional imports, no eval/exec/shell, workspace-confined relative paths, bounded inputs/outputs, symlinks skipped, no deletion. Network use only happens inside PyTDC loaders after explicit `--execute` (plus `--download` for MolGen corpora and checkpoint oracles); the oracle helper refuses remote-service, docking, distribution and composite oracles. R13: no credentials read; Dataverse access is public.
- **Modifications:** none - copied verbatim
- **Sandbox:** pending (sign-off prep). Second review: pending.
