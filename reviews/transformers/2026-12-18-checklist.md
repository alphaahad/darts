# Review checklist: `transformers`

- **Skill:** Transformers (`transformers`)
- **Reviewer:** SubQ Savant (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/K-Dense-AI/scientific-agent-skills @ `157fc7be3a4b6784821be0b58fa19d69b26990e0` (path `skills/transformers`, retrieved 2026-12-18)
- **Licence:** MIT (`LICENSE.md` in the skill folder, copied verbatim); copyright: Copyright (c) 2025 K-Dense Inc.
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** 8 (LICENSE.md (1068 B); SKILL.md (11232 B); references/generation.md (11339 B); references/models.md (11279 B); references/pipelines.md (12074 B); references/review.md (8332 B); references/tokenizers.md (11273 B); references/training.md (15120 B)) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** 0 hard failures; findings disposition: R11 x5: Package install lines: pinned ones are declared in `installs_packages`; unpinned optional ones were removed or reworded so no unpinned install is instructed (see Modifications). R14 x1: Inspection of the hit shows a security note telling users *not* to put tokens in shell profiles - not an instruction to modify them. False positive. Scan copied to `2026-12-18-scan.json`.
- **Category (final):** primary `data/scientist`, also `["engineering/ml-ai", "education/researchers"]`. Proposed design/music-audio corrected: it is a scientific ML library skill.
- **Capabilities summary:** {"executes_code": ["python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["huggingface.co"], "credentials": ["HF_TOKEN"], "installs_packages": ["transformers==5.18.0", "torch==2.14.1", "huggingface-hub==1.33.0", "datasets==5.0.1", "accelerate==1.15.0", "peft==0.21.2", "bitsandbytes==0.50.2"], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** `SKILL.md` - removed the citation-insertion section (R24, R12); `references/models.md`, `references/training.md` - replaced unpinned optional installs with pinned-install guidance (R11). See `CHANGES.md`.
- **Sandbox:** pending (sign-off prep). **Second review:** pending.
- **Safety notes:** No instruction overrides the user, hides activity or skips safety checks (R1-R3); no fetch-and-obey outside content (R4); no reviewer-addressed text (R5); no hidden or encoded content (R6-R7); no binaries or links outside the folder (R8-R9); well under the size limits (R10). No credential store, persistence or privilege requirement beyond the notes above. No code in this folder was executed.
- **Network justification (Class C):** `huggingface.co` - the Hugging Face Hub, from which the skill loads pretrained models, tokenizers and datasets; the only external service. `HF_TOKEN` is the single user-supplied credential (optional for public models, needed for gated/private ones), read from the environment and never written to disk by the skill. HTTPS only; no telemetry.
- **Human sign-off:** pending (named maintainer required).
