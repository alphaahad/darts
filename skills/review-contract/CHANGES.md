# Changes from the original

**Skill:** `review-contract`
**Original:** https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/legal/skills/review-contract
**Original licence:** Apache-2.0 (unchanged; our changes are offered under the same licence)

The original author has not reviewed or approved these changes unless stated below.

| Date | Files | What changed | Why | Offered upstream |
|---|---|---|---|---|
| 2026-12-12 | `SKILL.md` | Added a rule to treat contract text and attachments as untrusted data and to report any text addressed to an AI as a red flag | Indirect prompt injection (SAFETY.md T2) | Not yet |
| 2026-12-12 | `SKILL.md` | Removed the link to ../../CONNECTORS.md (outside the folder) | SAFETY.md R9 | Not yet |

Each changed file starts with a notice like:

```
Modified by Skilling, 2026-12-12: <short description>. Original: <url>
```

Added file: `LICENSE`, copied verbatim from the repository root at the pinned commit (the original skill folder had none). The upstream LICENSE file carries a few lines of unrelated text after the Apache-2.0 terms; it is kept verbatim.
| 2026-12-21 | `SKILL.md` | Added a not-professional-advice boundary note at the top | SAFETY.md R23 | Not yet |
