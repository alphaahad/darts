# Changes from the original

**Skill:** `accessibility-engineering`
**Original:** https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/accessibility-engineering @ `57d90c8b288b6d87787e6451f24af6e095ef4488`
**Original licence:** MIT (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `scripts/audit-a11y.sh` | Replaced `npx --yes` (downloads and runs packages without asking) with `npx --no`, which runs only installed copies of the pinned tools; added a message to install them first | SAFETY.md R11 | not yet |
| 2026-12-12 | `SKILL.md` | Same change in the audit commands; added a prerequisite note: tools pre-installed at pinned versions, or downloaded only after the user explicitly agrees, naming registry.npmjs.org and storage.googleapis.com; audit only URLs the user named | SAFETY.md R11, R12, section 5 | not yet |
| 2026-12-12 | `SKILL.md` | Removed links to files outside the skill folder (`../frontend-ui-engineering/SKILL.md`, `../../agents/accessibility-auditor.md`); the related skill is now mentioned by name only; also the code comment "Keep the JSON for the accessibility-auditor" became "Keep the JSON report" | SAFETY.md R9 | not yet |
| 2026-12-12 | `SKILL.md`, `source.json` | Added the missing download host `googlechromelabs.github.io` (chromedriver's installer); added a note to install the tools as exact dev dependencies with a lockfile and that @axe-core/cli pulls an unpinned latest chromedriver; declared the home and temp paths touched; changed "Internal tools are subject to the same regulations" to a country-qualified statement | SAFETY.md R11, R12, section 5; legal claim was region-specific | not yet |
| 2026-12-12 | `references/shared/accessibility-checklist.md` | Same `npx --no` change in its testing-tools block | SAFETY.md R11 | not yet |
| 2026-12-12 | `LICENSE` | Added: copied verbatim from the repository root at the pinned commit (the skill folder had none) | CREDITS.md (licence must travel with the files) | not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```
