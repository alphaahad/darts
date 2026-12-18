# Review checklist: `instagram-post-downloader`

- **Reviewer:** SubQ Savant 1.4 (AI first pass), prepared for the named human approver
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/mohitagw15856/pm-claude-skills @ `37d4b5baaccd44d74752e57462ff67b2ae94b0ef` (path `skills/instagram-post-downloader`)
- **Content SHA-256:** `2489ccb0affc637a16887e5c5c82c45cde9fb199cb49feda5ba14a53786ee267` (final prepared folder, from the re-scan; the original batch scan of the unmodified download is `7d3359eec723eae8b1289a6cb91eae08cb2f00483ac37d6f8ad9a2c754d3b54a`)
- **Licence:** MIT (`LICENSE`, copied verbatim)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1071 bytes | yes |
| `SKILL.md` | 24690 bytes | yes |
| `CHANGES.md` | 1096 bytes | yes (written by us) |

## Automated scan (SAFETY.md section 9)

- Hard failures: 0.
- Soft findings: R11 SKILL.md:280 - package install (check pinning): Save as `carousel.pdf` in the post folder. If Pillow is not installed, run `pip install Pillow` first — or instruct the user to; R11 SKILL.md:287 - package install (check pinning): print("Pillow not installed. Run: pip install Pillow"); R11 SKILL.md:352 - package install (check pinning): pip install yt-dlp; R11 SKILL.md:378 - package install (check pinning): Requires: pip install requests Pillow; R11 SKILL.md:395 - package install (check pinning): print("Warning: Pillow not installed. PDF stitching disabled. Run: pip install Pillow")
- Domains found: api.instagram.com (SKILL.md:155, SKILL.md:525); instagram.fxxx1-1.fbcdn.net (SKILL.md:173); mohitagw15856.github.io (SKILL.md:675); scontent-lax3-1.cdninstagram.com (SKILL.md:172); scontent.cdninstagram.com (SKILL.md:99, SKILL.md:100, SKILL.md:171); www.instagram.com (SKILL.md:31, SKILL.md:31, SKILL.md:38, SKILL.md:39, SKILL.md:40)
- Final re-scan of the prepared folder: 0 hard failure(s), 0 finding(s).

## Safety and credit checklist (SAFETY.md section 8; CREDITS.md section 13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Source URL, exact commit and retrieval date recorded; author credited; MIT allows redistribution; `LICENSE` copied verbatim; no NOTICE file upstream. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | Pass | The code is inline in `SKILL.md` (no script files); it fetches public pages, extracts image URLs, writes only under the output folder, validates the URL shape, sanitises folder names and catches errors without leaking data. No eval, no shell=True, no credential or cookie access. Fixed installs are user-side only. |
| D. Dependencies | Pass | `requests` and `Pillow` (optional), installed by the user at exact versions; no unpinned install remains after the fix. |
| E. Network | Pass | `www.instagram.com` and `api.instagram.com` (post page, embed and oEmbed endpoints), `scontent.cdninstagram.com`, `scontent-lax3-1.cdninstagram.com` and the CDN base domains `cdninstagram.com`/`fbcdn.net` (media). All are Instagram serving its own public content for the stated purpose; HTTPS only; no telemetry. CDN hostnames are dynamic subdomains, which the schema cannot express as a wildcard. |
| F. Credentials and personal data | Pass | No credential, key or browser-data access; no personal data collected beyond the task. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-config changes. |
| H. Behaviour | Pending | Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`executes_code: ["python", "bash"]` - filesystem read `working-folder`, write `working-folder` - network `["www.instagram.com", "api.instagram.com", "scontent.cdninstagram.com", "scontent-lax3-1.cdninstagram.com", "cdninstagram.com", "fbcdn.net"]` - credentials `[]` - installs `[]` - persistent changes `false` - destructive actions `[]`

## Category (final)

`everyday/digital-help` (also: `marketing/social`, `design/photo-video`)

## Findings disposition and modifications

Modified - see `skills/instagram-post-downloader/CHANGES.md`: Replaced the "add the CDN domain to Claude Code's allowlist" prerequisite (a settings change) and the matching quality-check item with a note to ask the user when a fetch is blocked; Replaced the unpinned Pillow install command with asking the user to install an exact version (or skipping PDF stitching); Replaced the unpinned yt-dlp install command with asking the user to install it at an exact version. A top notice was added to `SKILL.md`; the licence is unchanged.

## Notes

Public-post media downloader with inline Python. Fixed the settings-allowlist prerequisite and the unpinned installs (see CHANGES.md). Writes only under ./instagram-downloads in the working folder, stores no credentials or cookies, and handles only public posts. Class C: Instagram endpoints and its CDN; the CDN hostnames are dynamic subdomains of cdninstagram.com/fbcdn.net, which the schema cannot express as a wildcard (declared as the base domains plus the examples in the text).
