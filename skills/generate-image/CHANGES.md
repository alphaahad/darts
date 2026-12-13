# Changes from the original

**Skill:** `generate-image`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/generate-image @ `06ce43d059369d7e1d7c3dad9f9df57c120f9368`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-14 | `scripts/generate_image.py` | Removed upward/script-directory .env file scanning; read OPENROUTER_API_KEY only from --api-key or environment | SAFETY.md R13 | not yet |
| 2026-12-14 | `SKILL.md` | Removed .env scanning guidance, added explicit user confirmation before billed image generation calls, and removed 'Citing Scientific Agent Skills' section | SAFETY.md R13, R21, R24 | not yet |
| 2026-12-14 | `LICENSE.md` | Added: copied verbatim from repository root at pinned commit | CREDITS.md §4 | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-14: <short description>. Original: <url>
```
