# Review checklist: `patent-novelty-check`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/wanshuiyin/auto-claude-code-research-in-sleep @ `cc50a8d9471dc39dbda1c6487ffcb65deeda3e96` (path `skills/patent-novelty-check`)
- **Content SHA-256:** `1139c9528d6c3c276040eb40c3e2bff45ddb5902b4078b9aa29891ee2f41a51f`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 166 lines | yes |

## Findings disposition

No scanner findings. Instructions-only patent analysis workflow; the reviewer slot uses the harness's MCP model tools (user configuration) and the `../shared-references/` files it loads are outside this folder. Regulated field (legal/IP, R23): the original said only “advisory only”, so an “Advisory Boundary” section naming a registered patent practitioner was added - see Modifications.

## Capabilities

Instructions only - reads the invention brief and prior-art report in the working folder and writes `patent/NOVELTY_ASSESSMENT.md`; no bundled code, no network domain of its own, no credentials, no installs, no destructive actions.

## Modifications

Added an “Advisory Boundary” section to `SKILL.md` (not legal advice; consult a registered patent practitioner). Recorded in `CHANGES.md`; notice added at the top of `SKILL.md`.
