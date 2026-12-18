# Review checklist: `deploy-checklist`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-18
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `8c4d3998a134409430a7596fff7167de6260ed16` (path `engineering/skills/deploy-checklist`)
- **Content SHA-256:** `06288ceddff1ac40817ce4797f5729bb5f8ec79fb5f614ca6c2e525ac4640d6e` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 11607 bytes | yes |
| `SKILL.md` | 2389 bytes | yes |

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Soft findings: none
- Domains found: `www.apache.org` (the Apache licence URL in `LICENSE`; no network use)

## Safety and credit checklist (§8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; `LICENSE` copied verbatim. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No network use. |
| F. Credentials and personal data | Pass | No credential access; no personal data stored or sent. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read `working-folder`, write `none` - network `[]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`engineering/devops` - chosen from the skill's actual content.

## Findings disposition and modifications

Modified - see `skills/deploy-checklist/CHANGES.md`: Replaced dangling links outside this skill folder with plain text: ../../CONNECTORS.md. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

The referenced CONNECTORS.md is not part of this download, so the dangling link was reduced to plain text (R9). Connector mentions are optional; no connector is bundled and nothing is contacted. No code.
