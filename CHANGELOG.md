# Changelog

Changes to Skilling's standards and policies. Skill additions and removals are recorded in their own review records.

## 2026-12-12 (later)

- SAFETY.md v1.2: new rule R24 (a skill must not insert promotion, links or citations into the user's work unasked). While there is one maintainer, the second review for Class B/C may be a separate AI run; the named human still signs off.
- CREDITS.md: new "Verified creator" label for official publishers. It is a credit, not a safety pass.
- Schema: `verified-creator` label; review status `awaiting-sign-off`.
- CLAUDE.md: standing rules for sign-off, fixing skills ("modify and move") and the website.

## 2026-12-12

- **SAFETY.md v1.1:** new rule R23 for regulated fields (finance, legal, health): skills must not present themselves as professional advice, and must tell users when to see a qualified professional.
- **Taxonomy v1.0:** 19 markets and 135 roles, plus audience, level, task and tool facets (`taxonomy/taxonomy.json`, `TAXONOMY.md`).
- `source.json` gains a required `categories` block.
- `scripts/scan_skill.py`: first-pass automated scan.
- `candidates/`: first batch of skills found for review.

## 2026-12-11

- **SAFETY.md v1.0 (draft):** first version of the safety standard.
- **CREDITS.md v1.0 (draft):** first version of the credit and licence policy.
- Repository set up: layout, templates, `source.json` schema, issue forms.
