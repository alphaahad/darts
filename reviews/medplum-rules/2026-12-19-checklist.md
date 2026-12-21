# Review checklist: `medplum-rules`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/softspark/ai-toolkit @ `19be3110d382748e28eed7234f8886addb6f7213` (path `app/skills/medplum-rules`)
- **Content SHA-256:** `585ab20ace1a0f3ae1274e92e398e8dd5f0ab70448cbc29d6481b7cfa7c0f38d` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE` copied verbatim; no NOTICE upstream)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 201 | yes |
| `SKILL.md` | 271 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: none.
- Domains found: `hl7.org`, `loinc.org`, `snomed.info` (terminology URIs used in FHIR code), `example.com` (a test identifier system), `www.apache.org` (licence text). None is a service the skill contacts.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | No network use; the domains in the text are terminology identifiers. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "none" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`engineering/backend` (also: `health/health-admin`)

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

FHIR/Medplum coding standards for healthcare apps: never log PHI, least-privilege access policies, audit events never silently dropped, SMART scopes validated server-side. It is a coding-standards reference, not medical advice, so R23 does not apply. Apache-2.0 with no NOTICE and no filled-in copyright line upstream.
