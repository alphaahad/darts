# Review checklist: `legal-work-plugin`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/eigent-ai/agent-skills @ `d7d8b468c2eb74fbde1be7a946a3d8f24dd1a558` (path `skills/pdf-and-documents/legal-work-plugin`)
- **Content SHA-256:** `f51bc7c3b71decf67e945663ffdef03f60bae2850e2f85afb2970cde9e0a2db4`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 201 lines | yes |
| `SKILL.md` | 79 lines | yes |

## Findings disposition

No scanner findings; one R11 advisory - an unpinned `npx skills add anthropics/knowledge-work-plugins` install line for the upstream plugin. The skill itself installs nothing, so installs_packages is []. It mentions Slack, Box, Egnyte, Jira and Microsoft 365 “when configured” but contains no code or endpoints, so network is empty. Its metadata names anthropics/knowledge-work-plugins as the source repo; the credit is to the upstream owner we downloaded from, Eigent AI. R23: the Guardrails already say “Decision support only - not a substitute for licensed counsel”, which satisfies the professional-consultation requirement.

## Capabilities

Instructions only - reads contract and NDA text in the working folder and may write playbook notes there; no bundled code, no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.
