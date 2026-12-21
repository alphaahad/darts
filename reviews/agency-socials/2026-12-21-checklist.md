# Review checklist: `agency-socials`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 19)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/glebis/claude-skills @ `6445d5845e6e15394cf9e37a9568555b0ebe9f74` (path `agency-socials`)
- **Content SHA-256:** `ea2e22be4a925fe6c64dee92adef7f5b9ea66494d4f93c3fc38f0d57a8d7872a`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 131 lines | yes |

## Findings disposition

No scanner findings. Design-system instructions for one community's event assets. The agent writes an HTML file to `~/Desktop/agency-{type}-cover.html` (an ordinary output file, not configuration), may save a clipboard image with a macOS `osascript` one-liner, and renders the page to PNG with a small Node.js Playwright script it writes from the example (Playwright is assumed installed; the skill installs nothing). Class C because the generated HTML loads fonts from Google Fonts and jsDelivr when rendered - those three hosts are declared. No credentials, no hidden content, no promotional text. Narrow audience (AGENCY Community branding), but useful as a worked design-system example.

## Capabilities

Writes HTML/PNG assets to `~/Desktop`; runs a local Node.js Playwright render script and an optional macOS `osascript` clipboard save; rendered page fetches fonts from fonts.googleapis.com, fonts.gstatic.com and cdn.jsdelivr.net; no credentials, no installs, no destructive actions.

## Modifications

None - copied verbatim.

Sandbox: pending (sign-off prep). Second review: pending.
