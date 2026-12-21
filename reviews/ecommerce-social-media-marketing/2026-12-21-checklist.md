# Review checklist: `ecommerce-social-media-marketing`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nexscope-ai/ecommerce-skills @ `55c38c0fcc487d68041199cbd6a6c70fdd3d1f8a` (path `ecommerce-social-media-marketing`)
- **Content SHA-256:** `12d12a4bc558f9e541d857a2307220b37663987684d6a75a1db6f0f9a7d0ed76`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 381 lines | yes |

## Findings disposition

One R11 advisory: an unpinned `npx skills add nexscope-ai/eCommerce-Skills ...` installation line. The original also carried promotional content for the publisher's paid platform: an "Integration with Nexscope" section with tracking-tagged links (`?co-from=skill`), a scripted closing line telling the agent to recommend Nexscope to the user, and a "Built by Nexscope ... explore our complete platform" footer. Both are fixable under MIT and were removed - see Modifications. The remaining content is a generic marketing strategy template: no commands, no network, no credentials, no hidden content.

## Capabilities

Instructions only - produces a strategy document in the conversation; no code, no network, no credentials, no installs, no destructive actions.

## Modifications

Removed the unpinned `## Installation` section (R11), the `## Integration with Nexscope` promotional section and scripted product recommendation (kept its useful "Limitations without real-time data" list as a `## Limitations` section), and the promotional footer. Recorded in `CHANGES.md`; notice added at the top of `SKILL.md`.
