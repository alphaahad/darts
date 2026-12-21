# Review checklist: `generating-practice-questions`

- **Reviewer:** AI-assisted first pass (SubQ Savant subagent, batch 012 cluster 7); human sign-off pending
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/https-deeplearning-ai/sc-agent-skills-files path `L4/custom_skills/generating-practice-questions` @ `5ea6a7a1e11a02743932b28280b9da2c4e9a5cec`
- **Content SHA-256:** `1aaf95b1fdf06b0a53fd991c6e4a2f1e4980cc4460c9931a5d2060ab7d9d5b33` (from the scanner report)
- **Verdict:** Dropped - not copied into the collection
- **Licence found:** none found
- **Reviewer independence:** I did not write, contribute to, or have a stake in this skill.

## Files read

| File | Lines | Read in full |
|---|---|---|
| `assets/markdown_template.md` | 125 | yes |
| `assets/questions_template.tex` | 180 | yes |
| `references/examples_by_topic.md` | 478 | yes |
| `SKILL.md` | 153 | yes |

## Automated scan (SAFETY.md section 9)

Hard failures: 0. Findings: none.

## Reason for dropping

No licence: the skill folder ships no LICENSE and no repository-root licence file was found/downloaded with it. Under CREDITS.md section 2 that is link-only, so nothing was copied.

Read all 4 files: SKILL.md (153 lines), assets/markdown_template.md, assets/questions_template.tex and references/examples_by_topic.md. Instruction-only (Class A): it generates practice questions and templates; the Python snippets in the templates are example content, not bundled code. No network, credentials or destructive actions - the only blocker is the missing licence.

## Decision

**Dropped** - no files were copied to `skills/`.
