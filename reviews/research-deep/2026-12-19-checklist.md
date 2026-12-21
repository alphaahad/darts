# Review checklist: `research-deep`

- **Reviewer:** SubQ Savant 1.4 (AI first pass, batch 012 cluster 12), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/weizhena/deep-research-skills @ `6ce38f60e3f8b22502c29873f96503a4e0c5addb` (path `skills/research-codex-en/research-deep`)
- **Content SHA-256:** `50655e8581e0e7dc7bcad698266302b052b304b34415c2a84906df4f52c81a13` (from the automated scan)
- **Licence:** MIT (`LICENSE` copied verbatim)
- **Risk class:** A
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Lines | Read |
|---|---|---|
| `LICENSE` | 21 | yes |
| `SKILL.md` | 98 | yes |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: 2 non-hard R14 hits at `SKILL.md:54` and `SKILL.md:80`.
  - R14 at lines 54 and 80: the prompt template runs `python ~/.codex/skills/research/validate_json.py`. That is a read of the user's existing Codex validation script, not a persistent change; the skill writes only results JSON into the output folder. The script is not included in this package, so validation only works where the user already has it.
- Domains found: none.

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows hosting; upstream not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text (R1-R3), no fetch-and-obey (R4), no reviewer-addressed text (R5), no hidden or encoded content (R6-R7). |
| C. Code | N/A | No bundled code - instructions only. |
| D. Dependencies | N/A | None bundled. |
| E. Network | N/A | Research is done by background agents with the host's web tools; no fixed service is declared. |
| F. Credentials and personal data | Pass | See capabilities and notes; no credential store or browser data is read. |
| G. System integrity | Pass | No persistent changes outside the working folder beyond the declared write paths, no privilege elevation, no agent-config changes. |
| H. Behaviour | N/A | Class A - no bundled code or network. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: false` - filesystem read ["working-folder", "~/.codex/skills/research/validate_json.py (validation script, when present)"], write "working-folder" - network [] - credentials [] - installs [] - persistent changes `false` - destructive actions []

## Category (final)

`data/analyst` (also: `education/researchers`)

## Findings disposition and modifications

None - copied verbatim (`modified: false`).

## Notes

Orchestration instructions for launching background research agents from an `outline.yaml`: batch approval, resume from completed JSON, a fixed prompt template and per-item validation. It requires user approval before each batch and treats the outline as data.
