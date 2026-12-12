# Changes from the original

**Skill:** `literature-review`
**Original:** https://github.com/K-Dense-AI/scientific-agent-skills/tree/06ce43d059369d7e1d7c3dad9f9df57c120f9368/skills/literature-review @ `06ce43d059369d7e1d7c3dad9f9df57c120f9368`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed the "Citing Scientific Agent Skills" section, which told the agent to add the skill authors' paper to the user's manuscript or report and to fetch arXiv (one URL over plain http) | SAFETY.md R24 (unrequested promotion in user output); R12 (undeclared network use) | not yet |
| 2026-12-12 | `scripts/generate_schematic.py`, `scripts/generate_schematic_ai.py` | **Credential handling fixed.** As published, both scripts looked for an OpenRouter API key by reading every dotenv (dot-env) key file from the working folder up through each parent folder to the root of the drive (home folder included), plus the script's own folder. That code is removed: the key is now read only from the `OPENROUTER_API_KEY` environment variable, and no file is opened to find it | SAFETY.md R13 (reading credential files outside the working folder: the reason the published version was rejected) | not yet |
| 2026-12-12 | `scripts/generate_schematic.py`, `scripts/generate_schematic_ai.py` | Removed the `--api-key` command-line flag (a key on the command line is visible in process lists and shell history) and the constructor's key argument; error messages no longer suggest key files or the flag | SAFETY.md R13, checklist F | not yet |
| 2026-12-12 | `scripts/generate_schematic_ai.py` | Pinned `requests==2.34.2` in the install hint | SAFETY.md R11 | not yet |
| 2026-12-12 | `SKILL.md` | Compatibility line declares the services contacted and that the key comes only from the environment variable; schematics run only when the user asks, with a warning that prompts go to a paid third-party API; Pandoc, XeLaTeX and parallel-cli are user prerequisites (no brew/apt/uv tool installs during a task); parallel-cli is used only when the user has set it up and asks | SAFETY.md R11, R12, section 5 | not yet |
| 2026-12-12 | `references/core_workflow.md`, `references/example_workflow.md`, `references/search_and_citation.md` | parallel-cli use is qualified as optional, user-installed and only on the user's request | SAFETY.md R12 | not yet |
| 2026-12-12 | `LICENSE.md` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |
| 2026-12-12 | `scripts/search_databases.py`, `scripts/verify_citations.py`, `scripts/generate_pdf.py`, `scripts/generate_schematic.py`, `scripts/generate_schematic_ai.py` | Input and output paths (including `--output` / `-o`) must resolve, after following symlinks, inside the current working folder; anything outside is refused | Sandbox report: scripts read and wrote outside the working folder (checklist C) | not yet |
| 2026-12-12 | `SKILL.md`, `references/core_workflow.md`, `references/example_workflow.md`, `references/search_and_citation.md` | **parallel-cli removed** (second review): every parallel-cli command, the install and `PARALLEL_API_KEY` mention, the "parallel-web" integration entry and the sources that depended on it; example steps renumbered | It was a second paid third-party service with its own key and fetched arbitrary URLs, undeclared (SAFETY.md R12); maintainer decision | not yet |
| 2026-12-12 | `SKILL.md`, `references/core_workflow.md`, `references/example_workflow.md` | Replaced "run from the skill directory" with: run from your review workspace and call scripts by their skill-folder path (`<skill>/scripts/...`); `assets/review_template.md` is copied from the skill folder | The new path-confinement checks refuse workspace paths when run from the skill folder, and it would write review files into the skill folder | not yet |
| 2026-12-12 | `scripts/generate_pdf.py` | `--bibliography`, `--csl` and `--template` now go through the same working-folder check | Makes the earlier "input paths are confined" entry true (pandoc reads these files) | not yet |
| 2026-12-12 | `SKILL.md` | "Performing meta-analysis" reworded to "Planning meta-analyses and conducting scoping reviews (no meta-analysis engine is supplied)"; the web search note now says the agent's own web tools are not part of this skill | Honesty; maintainer decision on agent-owned web tools | not yet |


Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
