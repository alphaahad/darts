# Review checklist: `thunderwave`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/hmbown/wizards-of-the-ghosts @ `1f2e6a08f510d977ab86b6f145f2e9458b823e55` (path `generated/hermes/containment-and-intervention/thunderwave`)
- **Content SHA-256:** `0c9f18a571f42c1bec4b424057fe220a9212818387ade60358cec91d7cd55873`
- **Risk class:** n/a (not hosted)
- **Verdict:** **Dropped** - open-ended real-world/networked actions; capabilities cannot be declared

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 121 lines | yes |
| `SKILL.md` | 68 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

The skill's purpose is to 'trigger a dramatic, high-impact action' through any device, webhook or automation the user names. It is gated by explicit confirmation, but it names no service: the network domains and devices it would act on are open-ended, so an honest Class C declaration (each domain named and justified, SAFETY.md section 4) is impossible, and open-ended network access is not accepted. CC0-1.0 licence is fine; no scanner findings. Not hosted.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
