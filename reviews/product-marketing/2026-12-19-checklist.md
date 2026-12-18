# Review checklist: `product-marketing`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (path `skills/product-marketing`)
- **Content SHA-256:** `293df0eade4ba89eab10060be75b2ad8ff823f9c80bdc4f345d7ccba562b3c42`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `marketing/product-marketing` (also: `marketing/brand`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 4 of 4 in full

## Scan findings
- Hard failures: 0; findings: none.
- URL domains: github.com (a single link in `references/brand-voice.md`, not contacted at runtime).

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content; no commands to run. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No runtime network use; the domain is a text link. |
| F. Credentials and personal data | Pass | No credential access; the document is about the user's own product context. |
| G. System integrity | Pass | Writes only the context document inside the working folder; no privilege elevation or agent-configuration edits. |
| H. Behaviour | N/A | Class A: instructions only. |

## Credit (CREDITS.md section 13)
- Licence for the skill's own files: MIT - Pass
- SPDX identifier valid - Pass
- Hosting allowed (permissive) - Pass
- Authors credited: Corey Haines
- LICENSE verbatim; NOTICE: none present
- Source pinned to the exact reviewed commit - Pass
- Modifications recorded: none
- Labels: none

## Capability declaration
No code, no network, no credentials, no installs; reads the working folder; writes the context document (`.agents/product-marketing.md` or a named client folder) in the working folder; no destructive actions.

## Modifications
None - copied verbatim.

## Notes
Instruction-only skill maintaining a shared marketing context document. The `references/brand-voice.md` notes that some structure was adapted from Wispr Flow's MIT-licensed brand-voice skill - the attribution is retained.

## Decision
**Prepared** - awaiting named human sign-off.
