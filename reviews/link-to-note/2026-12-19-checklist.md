# Review checklist: `link-to-note`

- **Skill:** Link to Note (`link-to-note`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/ljyyano/skill-pack @ `36476990b3232d8ad3aa713b81a80bc265ba0c15` (path `skills/link-to-note`, retrieved 2026-12-19)
- **Content SHA-256:** `012a6926e3db83fe70b5bdc765edf27bcce0fd1ed19fae56f06fcbd6edece1f3` (from the automated scan)
- **Licence:** Apache-2.0 (`LICENSE`, copied verbatim); copyright: none stated
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 11357 bytes | yes |
| `SKILL.md` | 20618 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: 1 finding, non-hard: R16 shell-pattern on the `rm -rf` row of the Common Errors table (SKILL.md:499). The row says `rm -rf` is blocked by a hook and recommends `os.remove`; it is not a command the skill tells the agent to run. Cleanup uses `os.remove` on the skill's own temp files only.
- Domains found: `api.bilibili.com`, `dashscope.aliyuncs.com`, `www.apache.org`, `www.bilibili.com`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; Apache-2.0 allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | N/A | Nothing is installed by the skill. |
| E. Network | Pass | Declared domains: api.bilibili.com, www.bilibili.com, dashscope.aliyuncs.com, www.youtube.com, podcasts.apple.com, xiaoyuzhoufm.com - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["python", "bash"], "filesystem": {"read": "working-folder", "write": "working-folder"}, "network": ["api.bilibili.com", "www.bilibili.com", "dashscope.aliyuncs.com", "www.youtube.com", "podcasts.apple.com", "xiaoyuzhoufm.com"], "credentials": ["ALIYUN_API_KEY"], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`everyday/learning` (also: `media/creators`, `everyday/digital-help`)

## Findings disposition and modifications

No modifications - copied verbatim.

## Notes



The Bilibili REST API, DashScope ASR and OSS upload, and yt-dlp downloads are all HTTPS and named in the instructions. `ALIYUN_API_KEY` is read from the environment and never written. Audio is uploaded to DashScope's private OSS bucket, and the skill states its 48-hour retention and advises local ASR for confidential audio.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
