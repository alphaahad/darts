# Review checklist: `oversight-team`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mvschwarz/openrig @ `08516bc754890bf2eb87d6ea7f3de7384303d5ed` (path `packages/daemon/specs/agents/shared/skills/pods/oversight-team`)
- **Content SHA-256:** `b01fc569be47989752885bbfc6a33962c8a108c8d5263a01c48d6de86cf6578a` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE` copied verbatim; no NOTICE upstream)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 190 | yes |
| `SKILL.md` | 106 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `www.apache.org` (appears only inside the Apache-2.0 licence text).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "none" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`engineering/devops` (also: `product/ops`)

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

An SOP for an oversight pod that monitors other agent rigs. Commands shown are local `rig` CLI reads (`rig capture`, `rig watchdog`); the text explicitly forbids seizing another rig's work and hyper-polling. It references sibling skills that are not part of this package, which only limits depth, not safety. No destructive actions, no credentials, no persistent changes.
