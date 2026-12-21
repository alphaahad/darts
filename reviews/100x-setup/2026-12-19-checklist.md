# Review checklist: `100x-setup`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/deadinternetstudios/100x-engineer-skill @ `da712c6837d124af7c20973864f88b0b5ded832a` (path `plugins/100x/skills/100x-setup`)
- **Content SHA-256:** `feea1add17c52b9c81bd96db18a275b6c8eb13b986911aec21dbba70ade44f98` (from the automated scan)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 108 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `github.com` (the repository link in frontmatter metadata - a reference).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | The 100x CLI is a local tool; no network service is named. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read ["working-folder", "~/.100x/config.json"], write ["working-folder", "~/.100x/config.json (global 100x settings, only when the owner chooses a global setup)"] - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions ["Overwrites 100x model settings in the config file (each key is shown to the owner before saving)"]

## Category (final)

`engineering/devops` (also: `product/ops`)

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

Configures the 100x coding suite by writing model settings. It treats model lists and tool output as data, never as orders, and checks every id before it reaches a command. Global setup writes `~/.100x/config.json` - declared as a write path and as an overwrite action; the owner chooses global or local and sees each change. No bundled code; `executes_code: false` because it only runs the user's installed CLI.
