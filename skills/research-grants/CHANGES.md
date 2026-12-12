# Changes from the original

**Skill:** `research-grants`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/research-grants @ `06ce43d059369d7e1d7c3dad9f9df57c120f9368`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed the "Citing Scientific Agent Skills" section, which told the agent to add the skill authors' paper to the user's manuscript or report and to fetch arXiv (one URL over plain http) | SAFETY.md R24 (unrequested promotion in user output); R12 (undeclared network use) | not yet |
| 2026-12-12 | `SKILL.md` | Removed the figure step that ran another skill's script (skills/scientific-schematics/scripts/generate_schematic.py, not bundled here) with an OPENROUTER_API_KEY, its OpenRouter disclosure, and the matching "Integration with Other Skills" line; figures are now made in the user's usual tools | SAFETY.md R11 (runs unreviewed code), R13 (credential), R12 (undeclared service) | not yet |
| 2026-12-12 | `SKILL.md` | Dropped Bash from allowed-tools (the skill bundles no code) | SAFETY.md principle 3 (least privilege) | not yet |
| 2026-12-12 | `SKILL.md` | Compatibility line now limits web checks to the named official agency sites and drops the OpenRouter key | SAFETY.md R12, section 5 | not yet |
| 2026-12-12 | `LICENSE.md` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |
| 2026-12-12 | `references/broader_impacts.md` | Real partner names in the examples (North Carolina A&T, Howard, Morehouse, Spelman, the Navajo Nation, PATH, MSF, DHS, Museum of Science and Industry) replaced with bracketed placeholders; "a critical mistake that costs otherwise strong proposals their funding" changed to "a common weakness reviewers notice" | Copied examples would claim partnerships that do not exist; unsourced causal claim (honesty) | not yet |
| 2026-12-12 | `references/writing_principles.md` | "the practices that separate funded proposals from merely competent ones" changed to "practices that make proposals clearer to reviewers" | Contradicted the file's own statement that these heuristics do not predict funding | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
