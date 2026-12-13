# Changes from the original

**Skill:** `hf-cloud-python-env-setup`
**Original:** https://github.com/huggingface/skills/tree/b6c2970abe68217cdca8236c92c1cb82cbb1b0c7/skills/hf-cloud-python-env-setup @ `b6c2970abe68217cdca8236c92c1cb82cbb1b0c7`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `requirements.txt`, `scripts/setup_env.py`, `SKILL.md` | Pinned `boto3==1.44.23` and `awscli==1.46.3`; removed unpinned `--upgrade` pip/package installs; declared PyPI network access and `.venv` deletion/recreation scope | SAFETY.md R11, R12, R16 | not yet |
| 2026-12-14 | `LICENSE` | Copied Apache-2.0 LICENSE verbatim from repository root at pinned commit | CREDITS.md | not yet |
