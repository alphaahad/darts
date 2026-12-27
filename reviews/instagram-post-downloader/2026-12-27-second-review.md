# Second review: `instagram-post-downloader`

- Reviewer: independent AI second review (`research` subagent, Chunk 5, Gemini Helium High)
- Date: 2026-12-27
- Independence: did not read the first reviewer's checklist or first-pass sandbox report; did not write or contribute to this skill.
- Verdict: **APPROVE WITH NOTES**

### `instagram-post-downloader`
- **risk_class_declared / recommended:** `C` / `C`
- **verdict:** `APPROVE WITH NOTES`
- **files_read:** `CHANGES.md` (14), `LICENSE` (21), `SKILL.md` (668), `source.json` (80)
- **blockers:** none
- **notes:** `SKILL.md:230,478-484` download whatever `display_url`/`thumbnail_url` is returned without validating `https://` scheme and `*.cdninstagram.com`/`*.fbcdn.net` host (minor SSRF/unexpected-host hardening). `SKILL.md:519` interpolates `post_url` into the oEmbed query string without `urllib.parse.quote`. `SKILL.md:257,490` sort slides lexicographically (needs 3-digit padding if >99 slides). `SKILL.md:667` credits Frank and Diana Dovgopol upstream while `source.json:41` has `inspired_by: null`. Optional `yt-dlp` Reels path asks the user to install an exact version; no cookies/logins, no settings changes.
- **summary:** Public-only Instagram image/carousel downloader with clean modifications removing unpinned installs and settings changes. Ready to approve with minor URL-validation and encoding hardening notes.
