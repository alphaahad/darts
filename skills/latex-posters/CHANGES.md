# Changes from the original

**Skill:** `latex-posters`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/latex-posters @ `06ce43d059369d7e1d7c3dad9f9df57c120f9368`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `scripts/generate_schematic.py`, `scripts/generate_schematic_ai.py`, `references/ai_graphics_for_posters.md` | Removed upward and script-directory `.env` file scanning; read `OPENROUTER_API_KEY` from environment or `--api-key` only | SAFETY.md R13 | not yet |
| 2026-12-14 | `scripts/generate_schematic_ai.py`, `references/ai_graphics_for_posters.md` | Pinned `requests==2.34.2` in install instructions | SAFETY.md R11 | not yet |
| 2026-12-14 | `SKILL.md` | Required explicit user confirmation before billed OpenRouter API calls and removed the "Citing Scientific Agent Skills" section | SAFETY.md R21, R24 | not yet |
| 2026-12-14 | `LICENSE.md` | Copied verbatim from repository root at the pinned commit | CREDITS.md §4 | — |
