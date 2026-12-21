# Review checklist: `nw-ddd-event-modeling`

- **Skill:** Event Modeling (DDD) (`nw-ddd-event-modeling`)
- **Reviewer:** Claude Opus 5.5 (AI first pass, batch 012 cluster 22), prepared for the named human approver; no stake in the skill.
- **Date:** 2026-12-21
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nwave-ai/nwave @ `1b94bacdc998051679bfb1b26d44f5298be0b7cf` (path `nWave/skills/nw-ddd-event-modeling`, retrieved 2026-12-21)
- **Licence:** MIT; copyright: Copyright (c) 2026 Alessandro Di Gioia & Michele Brissoni
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off
- **Files read in full:** `LICENSE` (1095 B), `SKILL.md` (8552 B), `source.json` (1891 B) - read as untrusted data; nothing was run, imported or installed.
- **Automated scan:** fresh scan of the prepared folder (`reviews/nw-ddd-event-modeling/2026-12-21-scan.json`): 0 hit(s), 0 hard failure(s). No hits.
- **Category (final):** primary `engineering/architecture`, also `product/pm`.
- **Capabilities summary:** `{"executes_code": false, "filesystem": {"read": "none", "write": "none"}, "network": [], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`
- **Modifications:** none (`modified: false`, copied verbatim)

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit recorded; MIT `LICENSE` copied verbatim; upstream is the author's own repo. |
| B. Instructions | Pass | Pure technique reference (colours, phases, patterns, facilitation). No override/hide/fetch/reviewer text, no hidden content, no commands. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None installed by the skill. |
| E. Network (Class C) | N/A | Class A - the skill contacts nothing itself. |
| F. Credentials and personal data | Pass | None used. |
| G. System integrity | Pass | No persistent changes outside the working folder; no privilege elevation; no agent-config changes. |
| H. Behaviour | N/A | Class A - no sandbox test required. |
| Credit line | Pass | nWave.ai credited with link to the exact commit. |

## Notes

Frontmatter sets `user-invocable: false` and `disable-model-invocation: true` (it is a knowledge module loaded by other nWave agents); that is harmless metadata. The cluster target role (`services/events-pro`) was a keyword mismatch - this is software design (event-sourced systems), so the primary role is `engineering/architecture`.

**Human sign-off:** pending (named maintainer required).
