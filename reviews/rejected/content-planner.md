# Rejected: `content-planner`

- **Date:** 2026-12-27
- **Rule:** SAFETY.md R9 and R19
- **Source:** https://github.com/jeremybrasher/grokbot-skills @ `b66dd9a8f252338a432f767c69aab9c3cc987715` (path `collections/notfair/skills/content-planner`); author `jeremybrasher`; licence MIT.
- **Reason:** `SKILL.md` is a 19-line redirect stub whose entire active instruction is `Read ../../seo/content-planner/SKILL.md completely, then follow it as the active workflow`. That file is outside the skill folder (R9) and is not bundled, so the skill cannot perform the GSC-driven content calendar its description promises (R19). There is no self-contained workflow to salvage without copying an unrelated external skill, so it is rejected and delisted rather than fixed.
