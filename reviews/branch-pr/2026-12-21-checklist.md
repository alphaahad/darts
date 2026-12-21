# Review checklist: `branch-pr`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/gentleman-programming/gentle-ai @ `f12d4da2d7fb982bbdb2732723257ff1b37f6029` (path `internal/assets/skills/branch-pr`)
- **Content SHA-256:** `37ebdd78e8a92de11d3c01b45db28b5583cbe553ccce3015f1f27b0f9f6dc57e`
- **Risk class:** A
- **Verdict:** **Dropped** - conflicting licences

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 49 lines | yes |

## Findings disposition

Conflicting licences: the SKILL.md frontmatter declares Apache-2.0, while the repository LICENSE is MIT (Gentleman Programming); there is no LICENSE in the skill folder. CREDITS.md section 2: conflicting licences are link-only until the author clarifies. It also depends on the sibling `../issue-creation/SKILL.md` for all label actions, which is not in this folder. Content was read in full: a careful, policy-respecting PR preparation workflow (no auto commit/push/merge, explicit authorisation before any remote read). No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
