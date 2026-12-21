# Review checklist: `genre-creator`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 (AI first pass, batch 012 cluster 5)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills @ `f43666fb5885981e3a6bda3f40c59d3295124cea`
- **Content SHA-256:** `83091e8c9e5c2bc6a8fbd8a2c7080453ab0923215c68fb8a2e58a95f02d97cbd`
- **Risk class:** A
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 133 | yes |
| `LICENSE` | 116 | yes |

## Findings disposition

- Automated scan: 0 hard failures, 0 findings. `creativecommons.org` appears only in the CC0 text.
- R1-R5: none.
- R6-R7: none.
- Commands: no installs, no shell. Writes genre documentation files.
- Filesystem: writes inside the user's music-library plugin - `genres/`, `tools/mastering/genre-presets.yaml`, `skills/mastering-engineer/genre-presets.md` - declared as listed paths. Reads existing genre files and INDEX.md. No system files, no agent settings.
- Network: uses the agent's WebSearch to verify facts (origin years, artists, albums). No fixed domain, so `network` stays `[]`; fact-checking is part of the stated purpose.
- Credentials/personal data: none.
- R23: n/a.
- Quality guard: forbids guessing dates/albums and bans AI-cliche phrases.

## Capabilities

`executes_code: false` · filesystem read `working-folder`, write listed plugin paths · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

None - copied verbatim (`modified: false`).
