# Review checklist: `hunt-dispatch`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/elementalsouls/claude-bughunter @ `54a615a88344aca269882156db9fc83ad829f056` (path `skills/hunt-dispatch`)
- **Content SHA-256:** `20fe105783fb750a2ad7878816af45f4535a64308624ff450bce565824b45feb` (from the automated scan)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 387 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: 1 non-hard R13 hit at `SKILL.md:131`.
  - R13 at line 131: `/.env` appears as a fingerprint signal in the mapping table (`.js.map | swagger.json | /.env → hunt-source-leak`). Nothing reads env files; it is a path pattern to recognise.
- Domains: none fixed - testing targets are supplied by the operator at run time.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A (target supplied at run time) | Probes go only to hosts the operator names and asserts written authorization for; no fixed domain or credential is part of the skill. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read "working-folder", write "working-folder" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`engineering/security`

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

Authorized-security-testing skill loader. It states the engagement frame up front (written scope, findings not exploits, remediation is the point) and keeps subagent scope explicit. It contains probing command examples (`curl`), which is the nature of the skill; they run only inside an authorized engagement. No destructive action without operator direction.
