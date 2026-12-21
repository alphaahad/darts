# Review checklist: `env-setup-wizard`

- **Skill:** Environment Setup Wizard (`env-setup-wizard`)
- **Reviewer:** AI first pass (Batch 012 prep, cluster 21); reviewer independence: no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `env-setup-wizard`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE` copied verbatim); copyright: Copyright (c) 2025 OneWave AI
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** LICENSE (1067 B), SKILL.md (4185 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** `reviews/env-setup-wizard/2026-12-21-scan.json` (run on the prepared folder) - 0 hard failures. Findings: R13 credential-path SKILL.md:3 (.env file: description: Set up environment variables, .env files, and configurat); R13 credential-path SKILL.md:13 (.env file: 2. **Create .env structure** with proper organization); R13 credential-path SKILL.md:22 (.env file: ├── .env                  # Local development (git-ignored)); R13 credential-path SKILL.md:23 (.env file: ├── .env.example          # Template (committed to git)); R13 credential-path SKILL.md:24 (.env file: ├── .env.local            # Local overrides (git-ignored)); R13 credential-path SKILL.md:25 (.env file: ├── .env.development      # Development defaults); R13 credential-path SKILL.md:26 (.env file: ├── .env.production       # Production defaults); R13 credential-path SKILL.md:32 (.env file: ## .env.example Template); R13 credential-path SKILL.md:167 (.env file: .env); R13 credential-path SKILL.md:168 (.env file: .env.local); R13 credential-path SKILL.md:169 (.env file: .env.*.local); R13 credential-path SKILL.md:172 (.env file: !.env.example). Domains in text: resend.com, stripe.com. Suggested minimum class: A.
- **Findings disposition:** Scanner findings reviewed in context; see safety notes. No prompt injection, reviewer steering (R5), hidden content, exfiltration or credential access found on manual read.
- **Category (final):** primary `engineering/fullstack`, also `engineering/devops`.
- **Capabilities summary:** {"executes_code": false, "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}
- **Modifications:** none (`modified: false`, copied verbatim)
- **Safety notes:** Templates and guidance only. Mentions stripe.com and resend.com only as places a developer gets their own keys; the agent is not told to contact them. Empty placeholder values only, no real secrets. The 12 scanner R13 `.env` hits are this skill scaffolding .env/.env.example files and .gitignore rules for the user's own project; it never reads existing secrets or credential stores.
- **Human sign-off:** pending (named maintainer required).
