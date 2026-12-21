# Review Checklist - `analyzing-projects`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, opencode)
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)
- **Source:** https://github.com/cloudai-x/claude-workflow-v2 @ `3b5a89ec1c106dd387e372aec073f9401336382a` (path `skills/analyzing-projects`)
- **Licence:** MIT (`LICENSE`; Copyright (c) 2025-2026 CloudAI-X)
- **Files read:** LICENSE (21 lines), SKILL.md (160 lines) - every file read in full
- **Scan findings:** R11 shell-pattern at SKILL.md:141 - `npm install` appears only inside the example summary table the skill generates; it is not an instruction to install anything. No hard failures.
- **Capabilities:** instructions only - may read the working folder; no code execution, network, credentials, installs, persistent changes or destructive actions.
- **Modifications:** none - copied verbatim.
- **Notes:** Title and description match the content: a read-only codebase-analysis workflow (stack detection, structure map, pattern report). Commands shown are ordinary local inspection commands (`ls`, `cat`).
