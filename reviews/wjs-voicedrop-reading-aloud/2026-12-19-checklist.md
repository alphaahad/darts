# Review checklist: `wjs-voicedrop-reading-aloud`

- **Skill:** VoiceDrop Reading Aloud (`wjs-voicedrop-reading-aloud`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/jianshuo/claude-skills @ `bcc009747d2d2ef01b642d03b7d0f0c4f69a032d` (path `wjs-voicedrop-reading-aloud`, retrieved 2026-12-19)
- **Content SHA-256:** `49fe1598ce9857ae6fb523258de1db31ace50c338268da155be24499a5fc16f4` (from the automated scan)
- **Licence:** MIT (`LICENSE`, copied verbatim); copyright: Copyright (c) 2026 Jianshuo Wang (王建硕)
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 1082 bytes | yes |
| `SKILL.md` | 6587 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: 2 findings, non-hard: R13 credential-path on `source ~/code/.env` (SKILL.md:10 and 73). Fixed by the modification above: the .env file is no longer sourced or read.
- Domains found: `www.volcengine.com`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; MIT allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | Pass | Declared domains: www.volcengine.com - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["bash", "python"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["www.volcengine.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`design/music-audio` (also: `media/creators`)

## Findings disposition and modifications

Modified - see `CHANGES.md`. Removed `source ~/code/.env` (two places) and stated that credentials must come from the user's environment and must never be read or printed.

## Notes



The synthesis is done by the user's own local `tts.py`, which calls the Volcengine speech service; `www.volcengine.com` is the only domain named (documentation for voice types). The exact API host is set by that local tool, not by this skill. Credentials are the user's, never handled by the agent after the fix.

It depends on the user's own local `~/code/lab/volcano-tts/tts.py` and references another skill's verification script; neither is part of this download.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
