# Changes from the original

**Skill:** `compliance-check`
**Original:** https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/legal/skills/compliance-check
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Removed the link to ../../CONNECTORS.md (outside the folder); the skill uses no connectors | SAFETY.md R9 | Not yet |
| 2026-12-12 | `SKILL.md` | GDPR and UK GDPR data-subject request deadlines restated as one month, extendable by two further months (Art. 12(3)), instead of 30 + 60 days | Factual accuracy | Not yet |
| 2026-12-12 | `SKILL.md` | POPIA row in 'Other Key Regulations': 'required registration of processing' changed to 'Information Officer registration; prior authorisation for some processing' | The old wording overstated what POPIA requires | Not yet |
| 2026-12-12 | `LICENSE` | Replaced with the clean Apache-2.0 text from the upstream repository's initial commit (7c35640), which has no extra text | The root LICENSE at the pinned commit carries unrelated junk text after the Apache terms (from an outside PR); the licence terms are unchanged | n/a |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Added file: `LICENSE` (the original skill folder had none). It is the Apache-2.0 text from the upstream repository's initial commit 7c35640, not the root file at the pinned commit, because that file carries a few lines of unrelated text after the Apache-2.0 terms. The licence terms are identical.
