# Second review: `thumbnail-creator`

- Reviewer: independent AI second review (`research` subagent, Chunk 9, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **SEE BELOW**

### `thumbnail-creator`
- `risk_class_declared`: `C` | `risk_class_recommended`: `C`
- `verdict`: `REQUEST CHANGES`
- `files_read`: `source.json` (79L), `SKILL.md` (635L), `LICENSE` (21L), `CHANGES.md` (15L)
- `blockers`:
  - `SKILL.md:39` and `SKILL.md:243` (`SAFETY.md` §8 F): both instruct running `echo $GEMINI_API_KEY`, printing the raw API key to stdout/chat/logs. **Fix:** replace both with `[ -n "$GEMINI_API_KEY" ] && echo "GEMINI_API_KEY is set" || echo "GEMINI_API_KEY is not set"`, and record in `CHANGES.md`.
- `notes`: `SKILL.md:634` credits original creator Karen Spinner (Wondering About AI), who is missing from `source.json:28-34` (`CREDITS.md` §5/§12). `SKILL.md:163` allows one user-confirmed article URL fetch (read-only agent web fetch); `:69,188` mention an optional style image URL. `requests==2.32.4` is installed/checked (`:49,55,249`) but unused in `generate_image.py` (also unused `import base64` at `:348` and `genai_types` at `:353`). Good: `SKILL.md:208` requires user confirmation before API calls, and shell-profile persistence was already removed.
- `summary`: Otherwise clean, confirmation-gated Gemini thumbnail generator with pinned deps; blocked by two `echo $GEMINI_API_KEY` secret-printing commands (plus missing original-author credit in `source.json`).
