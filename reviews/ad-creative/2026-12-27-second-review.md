# Second review: `ad-creative`

- Reviewer: independent AI second review (`research` subagent, Chunk 1, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **REQUEST CHANGES**

### `ad-creative`
- **risk_class_declared:** C | **risk_class_recommended:** C (agree)
- **verdict:** `REQUEST CHANGES`
- **files_read:** `LICENSE` (21), `SKILL.md` (478), `source.json` (80), `assets/creative-review-template.html` (432), `evals/evals.json` (280), `references/awareness-headlines.md` (54), `references/creative-review-page.md` (109), `references/creative-roadmap.md` (118), `references/generative-tools.md` (598), `references/hook-system.md` (122), `references/imessage-video-ads.md` (197), `references/meta-creative-formats.md` (114), `references/motion-video-ads.md` (126), `references/platform-specs.md` (215), `references/short-form-video-specs.md` (213), `references/static-ad-templates.md` (458)
- **blockers:**
  1. `source.json:48` (`SAFETY.md` §5) — `capabilities.executes_code: false` under-declares runnable CLI commands in `SKILL.md:453` (`node tools/clis/google-ads.js`), `references/generative-tools.md:286,374,381,438,522,525,528` (`curl`, `git`, `make`, `ffmpeg`, `npx`), and `references/creative-review-page.md:99` (`vercel deploy`). **Fix:** declare the applicable interpreters/CLIs or explicitly mark them as optional user-run examples (not agent-executed).
  2. `source.json:51` (`SAFETY.md` §5) — `capabilities.filesystem.write: "none"` under-declares file writes in `SKILL.md:366-379` (`outputs/YYYY-MM-DD/INDEX.md`, `concepts/`, `images/`), `references/creative-review-page.md:96-99` (`outputs/YYYY-MM-DD/review.html`), and `references/creative-roadmap.md:65,89` (`roadmap.md`, `retros/YYYY-MM.md`). **Fix:** change `filesystem.write` to `"working-folder"`.
  3. `references/generative-tools.md:522,525,528` (`R11`) — unpinned `npx create-video@latest` and `npx remotion render`. **Fix:** pin exact versions or clearly label as user-run docs using explicit version placeholders instead of `@latest`.
  4. `references/creative-review-page.md:99` & `SKILL.md:444,458` (`R16`/`R21`) — `vercel deploy`, `google-ads campaigns create`, and ad-platform upload steps lack explicit user-confirmation gating. **Fix:** add explicit confirmation gates before deploying publicly or creating/uploading live campaigns.
- **notes:**
  - `assets/creative-review-template.html` is notably well-hardened: strict `JSON.parse()` on inert data script, `esc()` HTML escaping, `localImageSource()` blocks remote/protocol-relative URLs to prevent beaconing, and warns to escape `<` as `\u003c`.
  - `references/generative-tools.md:354,374` mentions local HTTP loopback `http://127.0.0.1:17493` (Voicebox); `imessage-video-ads.md:104,108` references `bigsoundbank.com` and `brandfetch.com` for manual asset sourcing.
  - `LICENSE:3` states `Copyright (c) 2025 Corey Haines`, while `source.json:37` states `2026`.
  - `source.json:4` description is truncated mid-word (`"No AI tells li"`).
  - `SKILL.md:461` transparently discloses that Magister is built by the repo maintainer (`R24`-compliant as a disclosed option).
  - Dangling references to sibling skills (`ads`, `marketing-loops`, `copywriting`, `social`, `video`, etc.) and unbundled `tools/clis/google-ads.js`.
  - `references/short-form-video-specs.md:182,190` advises street interviews are *"often better to fake"* (notes Grounded Inputs still apply; worth cautioning against deceptive undisclosed staging).
- **summary:** Strong grounding/compliance rules and a well-hardened HTML review template, but needs capability declarations updated (`executes_code`, `filesystem.write`), unpinned `npx` addressed (`R11`), and explicit confirmation gates added for deploy/upload steps (`R16`/`R21`).
