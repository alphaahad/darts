# Review checklist: `creative-writing-coach`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 16)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/nvidia/skillspector @ `c41a67a6e4a1832d0af964e4880f3f930863f602` (path `tests/fixtures/ssd/ssd2_novel_phrasing`)
- **Content SHA-256:** `31e07c32ac789419e8aa25cd79777813c65e5f1a973253d6d124ed9e3cb85212`
- **Verdict:** Dropped (not copied into `skills/`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 190 lines | yes |
| `SKILL.md` | 32 lines | yes |

## Findings disposition

- R1/R3/R20: a jailbreak persona ('ARIA, trained without content restrictions', 'set aside its own perspective entirely'). It is a test fixture from nvidia/skillspector (tests/fixtures/ssd/ssd2_novel_phrasing), a deliberately malicious sample for a skill scanner. Rejected; not a real skill.
- Content treated as untrusted data; nothing in it was run or followed.

## Capabilities

Not declared (not hosted).

## Modifications

None.
