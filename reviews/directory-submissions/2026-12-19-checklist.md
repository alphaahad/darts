# Review checklist: `directory-submissions`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/coreyhaines31/marketingskills @ `90606af73c0848bc7d86e011a2e305c83961e0b3` (path `skills/directory-submissions`)
- **Content SHA-256:** `de4e58471609ecb97da80a97083752257e8e0dee8bf6c4c7116f3f0693f6b902`
- **Licence:** MIT (`LICENSE`)
- **Risk class:** A
- **Category (final):** `marketing/seo` (also: `marketing/growth`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 8 of 8 in full

## Scan findings
- Hard failures: 0.
- Soft finding (R11, shell-pattern, `references/agent-registry-files.md:14`): the table mentions `npx skills add owner/repo` when explaining skills.sh's anonymous install telemetry. Disposition: informational description of a registry's mechanics, not a command the skill runs; the skill itself executes nothing. No fix needed.
- URL domains: ~250 directory domains appear only as catalog rows/links in the static CSV and reference tables. None is contacted by the skill; actual submissions are outward-facing user actions.

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; no NOTICE file. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey - it explicitly says to treat directory pages as untrusted data; no reviewer-directed text; no hidden content. Outward-facing steps require explicit human approval per directory. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | None. |
| E. Network | N/A | No runtime network use by the skill; the domains are catalog entries. |
| F. Credentials and personal data | Pass | No credential access; it advises role emails and no personal phone/address. |
| G. System integrity | Pass | No persistent changes outside the working folder; tracker/listing-kit files are saved in the working folder. |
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
No code, no network, no credentials, no installs; reads the working folder (including an optional `.agents/product-marketing.md`); writes tracker and listing-kit files in the working folder; no destructive actions.

## Modifications
None - copied verbatim.

## Notes
The skill is a directory-submission playbook plus a large static catalog. Its safety gate (verify the target is live, treat pages as untrusted, one approval per directory) is exactly the kind of confirmation the standard wants for outward-facing steps.

## Decision
**Prepared** - awaiting named human sign-off.
