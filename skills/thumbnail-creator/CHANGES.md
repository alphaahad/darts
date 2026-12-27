# Changes from the original

**Skill:** `thumbnail-creator`
**Original:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-18 | `SKILL.md` | Removed the instruction to persist `GEMINI_API_KEY` in `~/.zshrc`/`~/.bashrc`; it is now a session-only export | A persistent change outside the working folder (SAFETY.md R14) | Not yet |
| 2026-12-18 | `SKILL.md` | Pinned `google-generativeai==0.8.5`, `Pillow==11.3.0`, `requests==2.32.4` in every install line, the script's error hints and the troubleshooting table | Unpinned installs (SAFETY.md R11). Versions are the latest the reviewer knew at review time; update them deliberately | Not yet |
| 2026-12-18 | `SKILL.md` | Removed the `npx pm-claude-skills add` line | Runs an unpinned package from the registry (R11); the skill is already installed when it is used | Not yet |
| 2026-12-18 | `SKILL.md` | Article input is pasted text; a URL is fetched only when the user asks and confirms | Keeps network use bounded and declarable | Not yet |
| 2026-12-18 | `SKILL.md` | Removed the author's "Run this skill in your browser" promotional line | Keeps the skill free of promotion unrelated to the task (SAFETY.md R24 spirit) | Not yet |
| 2026-12-27 | `SKILL.md` | Replaced `echo $GEMINI_API_KEY` with non-secret presence check (2 places) | SAFETY.md §8 F (no printing secrets) | not yet |
