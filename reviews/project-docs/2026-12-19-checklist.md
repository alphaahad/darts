# Review Checklist - `project-docs`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, opencode)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/jezweb/claude-skills @ `1260fa7439b36b18dbf16648ccc7fb44783f6c23` (path `plugins/dev-tools/skills/project-docs`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2025 Jeremy Dawes (Jezweb))
- **Files read:** LICENSE (21 lines), SKILL.md (211 lines) - every file read in full
- **Scan findings:** R11 at SKILL.md:186-188 (`npx drizzle-kit`, `npx wrangler`) and R14 at SKILL.md:200 - the npx commands appear only as template rows for a generated DATABASE_SCHEMA.md, and the R14 hit is a note not to duplicate CLAUDE.md. No packages are installed by the skill. No hard failures.
- **Capabilities:** instructions only - reads source files and writes documentation into the working folder; no code execution, network, credentials, installs, persistent changes or destructive actions.
- **Modifications:** none - copied verbatim.
- **Notes:** Frontmatter allowed-tools: Read, Write, Edit, Glob, Grep, Bash. Writes docs/ inside the working folder and offers to update rather than overwrite existing docs. api.example.com is a documented placeholder in a template.
