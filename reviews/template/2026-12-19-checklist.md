# Review checklist: `template`

- **Skill:** Template (`template`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/guanyang/open-agent-hub @ `60265f5882fd68e2435381a4b34d5c855ec921ee` (path `template`, retrieved 2026-12-19)
- **Licence:** MIT (`LICENSE` in the folder, copied nowhere - dropped)
- **Risk class:** A
- **Verdict:** Dropped - not a usable skill

## Reason

The folder is an authoring scaffold, not a skill: the name is `replace-with-skill-name-using-hyphens`, the description is `Use when [describe triggering conditions...]`, and every section is a bracketed placeholder. It never triggers and performs no task, so it cannot be listed as a working skill (SAFETY.md §10.5: a skill that does not work is not listed). Nothing was copied into `skills/`.

Note: an earlier batch's `reviews/template/2026-12-18-*` record concerns a different upstream (`anthropics/skills`); this record is for `guanyang/open-agent-hub`.

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1065 bytes | yes |
| `SKILL.md` | 2238 bytes | yes |

## Automated scan

- Hard failures: 0; findings: 0.
