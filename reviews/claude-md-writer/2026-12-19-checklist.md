# Review Checklist - `claude-md-writer`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, opencode)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/onewave-ai/claude-skills @ `57e9c62bc97c0e941c79811f2a460bcb109bfa72` (path `claude-md-writer`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2025 OneWave AI)
- **Files read:** LICENSE (21 lines), SKILL.md (77 lines) - every file read in full
- **Scan findings:** R14 at SKILL.md:3,7,77 and R13 at SKILL.md:22 - the R14 hits are the skill's subject (it writes CLAUDE.md/AGENTS.md agent instruction files inside the user's repo); the R13 hit is a `needs .env.local` comment in an example dev command. No credential is read or written. No hard failures.
- **Capabilities:** instructions only - reads and writes the working folder (the project's CLAUDE.md/AGENTS.md); no code execution, network, credentials, installs, persistent changes or destructive actions.
- **Modifications:** none - copied verbatim.
- **Notes:** Frontmatter lists agent tools (Read, Write, Edit, Glob, Grep, Bash); file work stays inside the working repo and only the instruction file the user asked for is written.
