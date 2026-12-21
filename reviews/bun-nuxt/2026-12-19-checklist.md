# Review Checklist - `bun-nuxt`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, opencode)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/secondsky/claude-skills @ `2f4f79f84d87bb52fa492874e2584be67ad04196` (path `plugins/bun/skills/bun-nuxt`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2025 Claude Skills Maintainers)
- **Files read:** LICENSE (21 lines), SKILL.md (363 lines) - every file read in full
- **Scan findings:** R11 at SKILL.md:37 - `socket npm install` is named as an optional supply-chain audit step; R13 at SKILL.md:320 - `# .env` is a comment in an example environment file. Nothing is read from or written to a credential store. No hard failures.
- **Capabilities:** instructions only - works on the user's project in the working folder; no bundled code, no fixed network endpoint, no credentials, no installs by the skill, no persistent changes, no destructive actions.
- **Modifications:** none - copied verbatim.
- **Notes:** Tutorial/reference for the user's own Nuxt + Bun project. The only URL is api.example.com in example config. The skill itself contacts nothing and warns about scaffolding supply-chain risk.
