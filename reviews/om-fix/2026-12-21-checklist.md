# Review checklist: `om-fix`

- **Skill:** Open Mercato Apply Fix (`om-fix`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/open-mercato/skills @ `7af17b8458445ad1338dee9a7e58f742eb81582b` (path `skills/om-fix`, retrieved 2026-12-21)
- **Licence:** MIT (`LICENSE` in the folder; Copyright (c) 2026 Open Mercato)
- **Risk class:** C
- **Verdict:** Dropped - R21 autonomous tracker writes; not standalone (not hosted; link only)
- **Files read in full:** `LICENSE` (1070 B), `references/agentic-setup.md` (3207 B), `references/claim-pr.md` (22819 B), `references/review-report.md` (792 B), `references/rules.md` (6709 B), `SKILL.md` (8065 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** original download scan copied to `reviews/om-fix/2026-12-21-scan.json`. Hits: two R13 (`.env` named only in "never paste secrets" rules), one R14 (consult AGENTS.md/CLAUDE.md - read only), one R1 (quoted as an injection example to refuse). All are defensive, not the reason for dropping.
- **Capabilities summary:** not declared (not hosted)
- **Modifications:** none (not copied)

## Notes

MIT licence is fine, but the skill fails review: (1) R21 - `references/rules.md` mandates "Autonomous run - no user in the loop", and step 1 / `references/claim-pr.md` post claim comments, assign issues, apply labels and create/delete lock refs on GitHub/GitLab/Forgejo/Jira without per-action user confirmation; (2) step 0 auto-runs another skill (`om-setup-agent-pipeline`, `--defaults` when unattended) and loads repo-local `.ai/skills/om-fix/SKILL.md` and tracker descriptors as instructions; (3) it is step 3 of a five-skill chain and does not work standalone (needs `om-root-cause` output, `om-open-pr`, tracker descriptor files). Fixing would mean rewriting its autonomy model, beyond a minimal fix. The security-boundary text itself is careful (treats repo content as data, secrets hygiene). Raise with the user as a rejection. No copy made.

**Human sign-off:** pending (named maintainer required).
