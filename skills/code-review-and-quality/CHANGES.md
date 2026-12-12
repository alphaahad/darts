# Changes from the original

**Skill:** `code-review-and-quality`
**Original:** https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-review-and-quality @ `57d90c8b288b6d87787e6451f24af6e095ef4488`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `references/shared/performance-checklist.md` | The unpinned commands run through npx (`lighthouse`, `webpack-bundle-analyzer`, `vite-bundle-visualizer`, `bundlesize`) now use `npx --no` (installed, project-pinned copies only); the agent asks the user before adding or downloading a tool | SAFETY.md R11 | not yet |
| 2026-12-12 | `SKILL.md` | Step 2 mutation check: needs the user's agreement and a clean checkout or scratch copy, and the agent confirms the file is restored (`git diff` empty) before continuing | The step edited the user's source files unasked; a failed restore would leave a silent bug (R16) | not yet |
| 2026-12-12 | `SKILL.md` | Step 5: added that running a change's tests executes its code, so the agent asks the user before running anything from a pull request by someone outside the team | Running a stranger's PR tests runs untrusted code | not yet |
| 2026-12-12 | `LICENSE` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
