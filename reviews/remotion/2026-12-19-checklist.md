# Review checklist: `remotion`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 (AI first pass, batch 012 cluster 5)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/eigent-ai/agent-skills @ `d7d8b468c2eb74fbde1be7a946a3d8f24dd1a558`
- **Content SHA-256:** `afacf69340afdb25c52e164d5a579f7450a687f11d1fa8b4758f6e879b461133` (prepared version, after the fixes below)
- **Risk class:** B
- **Verdict:** Prepared (`awaiting-sign-off`)

## Files read

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` (upstream) | 94 | yes |
| `SKILL.md` (prepared) | 96 | yes |
| `LICENSE` | 201 | yes |

## Findings disposition

- Automated scan (upstream): 0 hard failures, 5 non-hard findings, all R11 shell-patterns: the upstream skill install line, `npx remotion render`, and unpinned `npm install` / `pip install manim` / `pip install elevenlabs`. **Fixed**: install line and install block removed, the section is now Prerequisites the user's project must provide, and rendering uses the project's local CLI (`npx --no-install remotion render`) or stops. The prepared version rescans with 0 hits.
- R1-R5: none.
- R6-R7: none.
- Code execution: the agent writes React/Manim code and may run the local renderer, so `executes_code: ["node", "python"]` and risk class B.
- Network: none after the fix (no package downloads); `network: []`.
- Credentials: none. `/video-toolkit` mentions the ElevenLabs SDK, but no key or env var is handled by the skill.
- Filesystem: reads and writes the working folder only.
- R23: n/a.
- Author note: the frontmatter says `author: remotion-dev` and links the Remotion repo, but the hosted source is the Eigent AI skill repository; the credit record names the upstream repository owner (Eigent AI). The Remotion project is credited by link inside the skill.

**Sandbox: pending (sign-off prep). Second review: pending.**

## Capabilities

`executes_code: ["node", "python"]` · filesystem read/write `working-folder` · network `[]` · credentials `[]` · installs `[]` · `persistent_changes: false` · destructive `[]`

## Modifications

Yes (`modified: true`, `changes_file: CHANGES.md`): removed install instructions (R11) and made rendering use the local CLI only. Notice added at the top of `SKILL.md`.
