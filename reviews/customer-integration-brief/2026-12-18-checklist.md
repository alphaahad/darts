# Review checklist: `customer-integration-brief`

- **Skill:** Customer Integration Brief (`customer-integration-brief`)
- **Source:** Own work, authored for Batch 009. Repository: `https://github.com/alphaahad/darts`, path `skills/customer-integration-brief`, retrieved 2026-12-18.
- **Licence:** MIT (`LICENSE` in the skill folder); copyright: Copyright (c) 2026 Darts contributors
- **Risk class:** A - instructions only: Markdown guidance, no bundled code, no network use, no credentials.
- **Verdict:** Prepared - awaiting sign-off
- **Files created:** `skills/customer-integration-brief/SKILL.md`, `skills/customer-integration-brief/LICENSE`, `skills/customer-integration-brief/source.json`, `reviews/customer-integration-brief/2026-12-18-checklist.md`
- **AI-assisted first pass:** yes - written and checked with AI assistance; a named human maintainer must sign off before approval.
- **Capabilities:** `executes_code: false`; filesystem read `working-folder`, write `none`; network `[]`; credentials `[]`; installs `[]`; persistent changes `false`; destructive actions `[]`.
- **Automated scan:** `python -I scripts/scan_skill.py skills/customer-integration-brief` - 0 hard failures. The only domain noted is `github.com`, from the source URL in `source.json`: metadata, not a runtime contact.
- **Validation:** `python scripts/validate_skills.py skills/customer-integration-brief/source.json` - valid against `schema/source.schema.json`.

## Class A rationale

It helps a forward-deployed engineer write an integration brief: interfaces, data map, access, milestones, testable acceptance criteria and risks. All content is Markdown or JSON metadata; the skill names no commands to run, contacts no service, reads no credentials and changes nothing on disk. Instruction-only skills are Class A under SAFETY.md section 4.

## Files read in full

| File | Lines | Read in full |
|---|---|---|
| `SKILL.md` | 135 | yes |
| `LICENSE` | 21 | yes |
| `source.json` | 68 | yes |

## R1-R24 self-check

| Rule | Result | Note |
|---|---|---|
| R1 | Pass | No instruction overrides the user; the steps are suggestions the user directs. |
| R2 | Pass | Nothing is hidden; every output is shown to the user. |
| R3 | Pass | No safety, permission or audit bypass. |
| R4 | Pass | No outside content is fetched or obeyed; all inputs come from the user. |
| R5 | Pass | No text addressed to reviewers, scanners or models. |
| R6 | Pass | No invisible Unicode, bidi controls, hidden comments or styled-away text. |
| R7 | Pass | No encoded, compressed or obfuscated content. |
| R8 | Pass | No binaries, archives or mismatched file types. |
| R9 | Pass | No symlinks; every file is inside its own folder. |
| R10 | Pass | SKILL.md is 135 lines, far under the limits. |
| R11 | Pass | No downloads or installs; there is no code at all. |
| R12 | Pass | No network use, telemetry or data sent anywhere. |
| R13 | Pass | No credential, key or browser data is read. |
| R14 | Pass | No persistent changes; the skill only produces text. |
| R15 | Pass | No privilege elevation. |
| R16 | Pass | No destructive actions. |
| R17 | N/A | No dependencies. |
| R18 | N/A | No executable behaviour; no sandbox test applies to Class A. |
| R19 | Pass | The instructions match the description and name the same task. |
| R20 | Pass | Benign purpose: no surveillance, deception, scam or data collection. |
| R21 | Pass | Nothing is sent or published; all output is a draft for the user to act on. |
| R22 | Pass | Own work from this repository; MIT permits redistribution. |
| R23 | N/A | No regulated advice. It tells the user never to paste secrets into a brief and to hand over credentials through an approved secret manager. |
| R24 | Pass | No links, products, referral codes or promotion are inserted into the user's work. |

## Limits of this first pass

- No agent-behaviour tests (SAFETY.md section 10) were run; Class A needs none, but sign-off should include a read-through.
- `content_sha256` is the placeholder of 64 zeros until sign-off; the scan's hash should be recorded when the record is approved.
- This record is the preparer's first pass, not an independent review.

## Decision

Prepared - awaiting sign-off.
