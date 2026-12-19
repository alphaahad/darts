# Changes

## 2026-12-19

- **SKILL.md** - replaced the two `python -m pip install -r requirements.txt`
  fallback lines (Step 3 and the failure-recovery table) with a request that the
  user install the dashboard's dependencies themselves in their own environment;
  added a modification notice at the top of the file.
  Why: SAFETY.md R11 rejects unpinned runtime installs; the agent must not install
  packages on its own.

The original skill is GPL-3.0; these changes stay under GPL-3.0.
Original: https://github.com/ricky-theseus/daisywriter/tree/afbc34234ee3a6794a6de6886fb85e54f3a97b5a/skills/webnovel/dashboard
