# Second review: `design-screen`

- Reviewer: deepseek-v4.1-flash-free (independent AI second review; free OpenCode model)
- Date: 2026-12-21
- Independence: did not read the first reviewer's checklist or sandbox report; did not write or contribute to this skill.
- Files read:

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 167 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 80 | yes (separately, for provenance/capability metadata) |

Also read: `reviews/design-screen/2026-12-19-scan.json`; re-scanned with `python -I scripts/scan_skill.py skills/design-screen` (0 hard failures; 2 R11 `npx` hits on lines 41–42, both exact-version pinned).

- Risk class: C (agree — following it installs and runs third-party Node packages from npm and executes local kit scripts)
- Verdict: APPROVE WITH NOTES
- Blockers: none
- Notes:
  - Provenance: MIT licence verbatim, matches `source.json` (Copyright (c) 2026 Thientan Soparat); commit pinned; path `.claude/skills/design-screen`; unmodified. Scan hash equals `source.json` `content_sha256`.
  - Instructions are clean: no override/hide/skip-confirmation text effectively used, no reviewer-directed text (R5), no hidden or encoded content, no external URL fetch-and-follow (R4).
  - `npx ux-ui-agent-skills@3.1.1 init` and `npx skills@1.7.6 add` are version-pinned (line 41–42) and declared in `installs_packages`, network `registry.npmjs.org`. Note: version pinning only — `npx` will still execute the package's install scripts on the user's machine, and there is no integrity hash. The skill's own Step 0 makes this safe-by-default: without the kit it declares guidance-only mode and refuses to claim unmeasured gate results (lines 46–55, 148–149), which is good fail-safe behaviour.
  - Reads `${CLAUDE_SKILL_DIR}/../../../tokens`, `.../taste/...`, `.../scripts/*.mjs` and `.../examples/...` — files outside the skill folder, from the kit install. Declared as "UX/UI kit install (external, when present)" in `capabilities.filesystem.read`; acceptable, though a stricter wording would name the path.
  - Line 108 "Load `design-doctrine` and follow it" and line 158 "Run `/critique`" point to kit content/slash command not hosted in this skill folder. Indirect-instruction source is the pinned kit, not the open web, so not R4, but worth noting for reviewers of the kit.
  - No `GATE`/`wcag` numbers are asserted unmeasured; the content itself shows the same discipline it asks for.
