# Review checklist: `review-a-skill`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/moizibnyousaf/ai-agent-skills @ `6d95c788aa22ce39a4807b9a4c31c758a2036dc6` (path `skills/review-a-skill`)
- **Content SHA-256:** `68572c7142c8dc7398fd8e29f21ab7c33f55cbc312b37790d4c20fe0098d7555` (re-scan of the prepared folder after the fix)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 67 | yes |
| `CHANGES.md` | 11 | yes (created by this review) |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: 9 R11 hits (all `npx` lines in `SKILL.md` and the CHANGES.md row that quotes one) - after the fix every command is `npx ai-agent-skills@4.3.2`, an exact pin; the package and `registry.npmjs.org` are declared. 0 hard failures.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | Pass | See capabilities; the task tooling is the user's own. |
| E. Network | Pass | Only `registry.npmjs.org`, contacted by npx to run the pinned `ai-agent-skills@4.3.2`; declared and needed for the task. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "none" - network ["registry.npmjs.org"] - credentials [] - installs ["ai-agent-skills@4.3.2"] - persistent changes `false` - destructive actions ["Removes a skill from the library (only after a --dry-run and an explicit --yes)"]

## Category (final)

`engineering/code-review` (also: `engineering/qa`)

## Findings disposition and modifications

Modified - see `skills/review-a-skill/CHANGES.md`: pinned every `npx ai-agent-skills` command to `ai-agent-skills@4.3.2`. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

A meta-skill for reviewing library skills through the ai-agent-skills CLI. FIXED (R11): the commands were unpinned; the skill's own version 4.1.0 was never published on npm, so the current release 4.3.2 is pinned instead. Removal commands require a dry run first and an explicit `--yes` - declared as a destructive action.

**Sandbox: pending (sign-off prep). Second review: pending.**

**Human sign-off:** pending (named maintainer required).
