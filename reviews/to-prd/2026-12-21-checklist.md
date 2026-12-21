# Review checklist: `to-prd`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 18)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/yikart/aitoearn @ `13c893d103f98d1698ab12749072ff88c48c3995` (path `project/aitoearn-backend/.agents/skills/to-prd`)
- **Content SHA-256 (as downloaded):** `3c74aa5ea45825fe2a6ec49ef94f65ad53771010a0757f8948af1d73997769f9`
- **Risk class:** A
- **Verdict:** **Dropped** - copy of another author's skill (take from the original)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 76 lines | yes |

## Findings disposition

Scanner: 0 hard failures; soft findings: none; domains seen: none.

Provenance: this is a vendored copy of Matt Pocock's `to-prd` skill inside the AiToEarn application repository (`.agents/skills/`); the text itself tells the agent to run `/setup-matt-pocock-skills`. AGENTS.md: never take a skill from a repository that copies other people's skills - take it from the original author's repository (`mattpocock/skills`) and credit him. The yikart MIT licence (Copyright AiToEarn) does not establish who wrote this file. Content was read in full: it turns conversation context into a PRD and publishes it to the project issue tracker with a `ready-for-agent` label without a confirmation step before publishing - the original-source review should add one (R21). No copy is made.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
