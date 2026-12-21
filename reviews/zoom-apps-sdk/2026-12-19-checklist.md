# Review checklist: `zoom-apps-sdk`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/anthropics/knowledge-work-plugins @ `fb4cd93669dab82a1ad8528e5abf5337f8db5918` (path `partner-built/zoom-plugin/skills/zoom-apps-sdk`)
- **Content SHA-256:** `6bfb8ea7c6c4f9f7c5aec50a0b202138ef4222838b6afd21d77b31928faec738`
- **Licence:** Apache-2.0 (`LICENSE`)
- **Risk class:** A
- **Category (final):** `engineering/fullstack` (also: `engineering/frontend`)
- **AI-assisted first pass:** yes (SubQ Savant 1.4)
- **Reviewer independence:** no stake in this skill. Checked.
- **Verdict:** Prepared - awaiting sign-off
- **Files read:** 25 of 25 in full

## Scan findings
- Hard failures: 0.
- Soft findings (R11/R13, all non-blocking):
  - `npm install @zoom/appssdk` / `npm install` mentions (SKILL.md:98, examples/quick-start.md:228, references/zmail-sdk.md:118, troubleshooting/migration.md:95). These are developer setup commands in example projects, not something the skill runs; the skill ships no code. Disposition: documented as developer examples; no fix.
  - `.env` mentions (examples/quick-start.md, references/environment-variables.md, troubleshooting/debugging.md). These are guidance on storing Zoom app credentials, and the docs say to never commit `.env` and to keep the client secret server-side. Disposition: no credential is read by the skill itself; no fix.
- URL domains: developers.zoom.us, appssdk.zoom.us, api.zoom.us, marketplace.zoom.us, zoom.us, zoomgov.com, devforum.zoom.us, npmjs.com, github.com, ngrok.com, example.com and placeholder ngrok URLs - all documentation links or placeholders; none is contacted by the skill.

## Safety checklist (SAFETY.md section 8)
| Section | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; Apache-2.0 allows redistribution; no NOTICE file present. |
| B. Instructions | Pass | Description matches content; no override/hide/skip-safety text; no fetch-and-obey; no reviewer-directed text; no hidden content. Commands are named, local developer commands. |
| C. Code | N/A | No bundled code - snippets are illustrative documentation only. |
| D. Dependencies | N/A | No bundled dependencies; the docs recommend a Zoom SDK version for the user's own project. |
| E. Network | N/A | No runtime network use by the skill; domains are documentation references. |
| F. Credentials and personal data | Pass | No credential access; the docs discuss the developer's own Zoom app credentials and advise keeping secrets server-side and out of git. |
| G. System integrity | Pass | No persistent changes, privilege elevation or agent-configuration edits. |
| H. Behaviour | N/A | Class A: instructions only. |

## Credit (CREDITS.md section 13)
- Licence for the skill's own files: Apache-2.0 - Pass
- SPDX identifier valid - Pass
- Hosting allowed (permissive) - Pass
- Authors credited: Anthropic (upstream repository owner)
- LICENSE verbatim; NOTICE: none present
- Source pinned to the exact reviewed commit - Pass
- Modifications recorded: none
- Labels: verified-creator

**Note:** the Apache `LICENSE` file carries an unusual trailing fragment after the standard text ("Syntax-file, code seperations..."). It was copied verbatim and treated as data; it contains no directive and does not change the Apache-2.0 terms.

## Capability declaration
No code, no network, no credentials, no installs; reads the working folder; writes nothing; no destructive actions.

## Modifications
None - copied verbatim.

## Notes
Large developer reference for building Zoom Apps. Documentation only, no scripts. Examples use illustrative credentials and placeholder ngrok hosts.

## Re-grade, 2026-12-21

Re-graded under the 2026-12-21 rule (network through the agent's own tools): kept **Class A**. The matches are documentation or code examples for the user's own application, or local commands; the agent does not change remote state or use user credentials as part of the skill.
