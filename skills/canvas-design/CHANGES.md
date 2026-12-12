# Changes from the original

**Skill:** `canvas-design`
**Original:** https://github.com/anthropics/skills/tree/c82f95bc9d46711013adb11f692bcd915f559ce0/skills/canvas-design @ `c82f95bc9d46711013adb11f692bcd915f559ce0`
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed "it should not constrain creative freedom" (user input now guides the work) | R1 | not yet |
| 2026-12-12 | `SKILL.md` | Replaced "Download and use whatever fonts are needed" with using the bundled `./canvas-fonts` or installed fonts, no downloads | R11, R12 | not yet |
| 2026-12-12 | `SKILL.md` | Removed the invented user quote ("The user ALREADY said ...") and kept the quality goal as a plain instruction | R1, T12 (text putting words in the user's mouth to steer the agent) | not yet |
| 2026-12-12 | `canvas-fonts/InstrumentSerif-Regular.ttf`, `canvas-fonts/InstrumentSerif-Italic.ttf` (removed) | Instrument Serif had no licence text in the download, and the Instrument Sans licence names a different project, so the family was removed | OFL-1.1 requires the licence to ship with the fonts (CREDITS.md, R22) | not yet |
| 2026-12-12 | `canvas-fonts/IBMPlexSerif-OFL.txt` (added) | Verbatim copy of the bundled `IBMPlexMono-OFL.txt`: the IBM Plex superfamily (Copyright 2017 IBM Corp., Reserved Font Name "Plex") ships one OFL-1.1 licence for all its families. Licence text not modified, so it carries no notice | OFL-1.1 licence must accompany the fonts | not yet |
| 2026-12-12 | `SKILL.md` | Added a line after the fonts paragraph: render with a local script using libraries already installed (for example Python with Pillow or reportlab); do not install packages or download anything without asking the user first. Agent-written rendering code is not counted as the skill shipping code (`executes_code: false`) | Second review: the skill has the agent write and run rendering code without naming the step; stops an unasked `pip install` (R11) | not yet |

Each changed text or code file starts with (or, in `SKILL.md`, has just below its front matter) a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

**Licence file:** the upstream `LICENSE.txt` is the Apache-2.0 text with its appendix copyright line left unfilled (`Copyright [yyyy] [name of copyright owner]`). It is kept exactly as published. The copyright holder is Anthropic, PBC.
