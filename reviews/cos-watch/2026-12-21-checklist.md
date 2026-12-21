# Review checklist: `cos-watch`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/sno-ai/agent-skills @ `43ce7d65d244d1ba9f269dbb9a72ded046ca9727` (path `skills/T-delegation-and-work-orders/cos/skills/cos-watch`)
- **Content SHA-256:** `8f13240a37ab202ce1ec97f6accf531c88aed8ee5dbc94f635c841f8293eb9e0`
- **Risk class:** n/a (not hosted)
- **Verdict:** **Dropped** - internal overlay of another skill; writes outside the working folder

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 176 lines | yes |
| `scripts/selftest/run-selftest.sh` | 5 lines | yes |
| `scripts/selftest/text-check.py` | 20 lines | yes |
| `SKILL.md` | 207 lines | yes |

## Automated scan

Scanner: 0 hard failures, 0 hits.

## Findings disposition

Its own description says it is loaded ONLY by the `cos` core and must NEVER be invoked directly; it needs the `cos`/`pl` skills' scripts (`cos-roster.sh`, `cos-claim.sh`, `log-watch.sh`) and the `sno` CLI, none of which are in the folder. It also writes a registry under `$HOME/.local/state/pl-registry.tsv` (outside the working folder, R14), arms recurring self-wakeups (`sno heartbeat`), and reopens agent sessions on its own authority. Bundled `scripts/selftest/*` only checks SKILL.md text (benign). Apache-2.0. Not hosted.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
