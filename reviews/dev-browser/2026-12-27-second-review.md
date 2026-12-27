# Second review: `dev-browser`

- Reviewer: independent AI second review (`research` subagent, Reclassified Set 1)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist, audit, or sandbox report; did not write or contribute to this skill.

### `dev-browser`
- **risk_class_declared**: `C`
- **risk_class_recommended**: `C`
- **verdict**: `APPROVE WITH NOTES`
- **files_read**:
  - `skills/dev-browser/SKILL.md` (32 lines)
  - `skills/dev-browser/source.json` (72 lines)
  - `skills/dev-browser/CHANGES.md` (11 lines)
  - `skills/dev-browser/LICENSE` (21 lines)
- **blockers**: `none`
- **notes**:
  - The prior R11 issue (unpinned global `npm install`) is cleanly fixed and documented in `CHANGES.md` and `SKILL.md:6,13-15` (requires user-installed exact version; `dev-browser install` Chrome download requires asking the user first).
  - `source.json:48` declares `executes_code: false` (no bundled scripts), though the skill runs user/agent-written Puppeteer JS snippets via the `dev-browser` CLI and operates persistent named browser profiles across user-specified URLs.
  - MIT license and `Copyright (c) 2026 Sawyer Hood` match `LICENSE`; `CHANGES.md` and `SKILL.md` notice comply with `CREDITS.md` §6.
- **summary**: Compact browser-automation skill using the `dev-browser` CLI; the unpinned runtime install has been removed per R11 and properly documented in `CHANGES.md`.

---
