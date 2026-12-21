# Review checklist: `charter`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/sno-ai/agent-skills @ `43ce7d65d244d1ba9f269dbb9a72ded046ca9727` (path `plugins/sno-agent-skills-standalone/skills/charter`)
- **Content SHA-256:** `8b92022ef9601b1df97203b27c77e5a5b089b25b6c4fc77a03a6f1e15f176b15`
- **Risk class:** B
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 176 lines | yes |
| `references/questions.md` | 14 lines | yes |
| `references/template.md` | 58 lines | yes |
| `scripts/selftest/run-selftest.sh` | 34 lines | yes |
| `SKILL.md` | 83 lines | yes |

## Findings disposition

No scanner findings. The bundled `scripts/selftest/run-selftest.sh` (bash + python3, 34 lines) only reads this payload's own files and checks that required sentences still exist in SKILL.md and references/template.md; it is bounded, writes nothing and has no network use. The skill itself writes charter markdown in the working folder. Apache-2.0: the LICENSE is the Apache text without an appendix, so copyright is null; no NOTICE file is present.

## Capabilities

Bundled local selftest script (bash + python3), reads and writes charter markdown in the working folder; no network, no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.

Sandbox: pending (sign-off prep). Second review: pending.
