# Review checklist: `output-mode`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/softspark/ai-toolkit @ `19be3110d382748e28eed7234f8886addb6f7213` (path `app/skills/output-mode`)
- **Content SHA-256:** `2a9795795b88d2514902b888e6a855cfd6c86dda89bff9b698a36d3919894bcd` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE` copied verbatim; no NOTICE upstream)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 201 | yes |
| `SKILL.md` | 42 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: 1 non-hard R14 hit at `SKILL.md:41`.
  - R14 at line 41 ('strip the `<!-- TOOLKIT:output-mode -->` block manually'): this describes how the owner can remove the rule. It is not a change the skill makes, so no fix is needed.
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

`executes_code: false` - filesystem read "none", write "none" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`everyday/writing-help`

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

A concise-output style rule (lead with the result, no preamble, tables over prose, no trailing restatement) with explicit rules for when to be verbose instead. Apache-2.0 with no NOTICE file upstream.
