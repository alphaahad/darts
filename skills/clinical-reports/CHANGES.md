# Changes from the original

**Skill:** `clinical-reports`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/clinical-reports @ `06ce43d059369d7e1d7c3dad9f9df57c120f9368`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed the "Citing Scientific Agent Skills" section, which told the agent to add the skill authors' paper to the user's manuscript or report and to fetch arXiv (one URL over plain http) | SAFETY.md R24 (unrequested promotion in user output); R12 (undeclared network use) | not yet |
| 2026-12-12 | `SKILL.md` | Compatibility line: replaced "network access is needed only to review current public guidance" (open-ended browsing) with: the agent does not browse; the qualified reviewer checks current guidance using references/sources.md | SAFETY.md R12 (undeclared, open-ended network use) | not yet |
| 2026-12-12 | `LICENSE.md` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |
| 2026-12-12 | `scripts/_common.py`, `SKILL.md` | `-o` / `--output` paths must resolve inside the current working folder (shared helper used by every script); documented in SKILL.md | Sandbox report: outputs could be written outside the working folder (checklist C) | not yet |
| 2026-12-12 | `SKILL.md` | Line 34: replaced "Public official guidance may be retrieved separately using only public URLs…" with a no-browsing instruction; the qualified reviewer checks current guidance using references/sources.md | SAFETY.md R12 (contradicted `network: []`) | not yet |
| 2026-12-12 | `SKILL.md` | Line 74: replaced "check the live official source…" with telling the user which entries the qualified reviewer must check | SAFETY.md R12 | not yet |
| 2026-12-12 | `scripts/_common.py`, `scripts/generate_report_template.py`, `SKILL.md` | Input files must also resolve inside the working folder (`local_input_path` and `load_json_object` take a `root`; the bundled-template copy passes the assets folder as root); SKILL.md now says "Input and output paths" | Declared `filesystem.read` is `working-folder` but any .json/.csv path was readable | not yet |
| 2026-12-12 | `SKILL.md` | Privacy section: added that the methods are US (HIPAA) and other law (e.g. EU/UK GDPR) applies elsewhere; route table: Laboratory row now says "42 CFR 493.1291 (US CLIA)" | US-only rules were presented as universal | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
