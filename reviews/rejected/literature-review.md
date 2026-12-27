# literature-review

- **Source:** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d/skills/literature-review) (MIT)
- **Date:** 2026-12-12 (batch 001 first-pass review)
- **Decision:** Rejected as published.
- **Rule(s):** R13 (credential access outside its folder)
- **Reason (batch 001 README):** To find an OpenRouter API key it reads every `.env` file from the working folder up to the root of the drive (home folder included). Only that key is sent, to openrouter.ai, but reading credential files outside the working folder is an automatic rejection. Also: self-citation and arXiv fetch section; `--api-key` exposes the key in process lists; many services undeclared. Could be resubmitted once fixed.
- **Follow-up (2026-12-12):** Remediated and approved on `2026-12-12` (`skills/literature-review/source.json`); kept here as historical record of the initial rejection.
