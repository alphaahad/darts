# Review checklist: `cloud-uploader`

- **Skill:** Cloud Uploader (`cloud-uploader`)
- **Reviewer:** SubQ Savant 1.4 (AI first pass); reviewer independence: no stake in the skill.
- **Date:** 2026-12-19
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/bitwize-music-studio/claude-ai-music-skills @ `f43666fb5885981e3a6bda3f40c59d3295124cea` (path `skills/cloud-uploader`, retrieved 2026-12-19)
- **Content SHA-256:** `ce623a23ad9d492aaad52baea2b0bea9437d83d30b994a8efbd2245a08209e55` (from the automated scan)
- **Licence:** CC0-1.0 (`LICENSE`, copied verbatim); copyright: none stated
- **Risk class:** C
- **Verdict:** Prepared - awaiting sign-off

## Files read in full

| File | Size | Read |
|---|---|---|
| `LICENSE` | 6556 bytes | yes |
| `SKILL.md` | 8630 bytes | yes |

All files were read as untrusted data; nothing was run, imported or installed.

## Automated scan (SAFETY.md §9)

- Hard failures: 0.
- Findings: 2 findings, non-hard: R11 on `pip install -r requirements.txt` / `pip install boto3` (user-run prerequisites, not executed by the skill), and the credential-exposure issue fixed above (the scanner did not flag the `cat`).
- Domains found: `creativecommons.org`

## Safety and credit checklist (SAFETY.md §8; CREDITS.md §13)

| Item | Result | Note |
|---|---|---|
| A. Provenance and licence | Pass | Exact commit and retrieval date recorded; CC0-1.0 allows redistribution; licence file copied verbatim; upstream repository not an impersonating fork. |
| B. Instructions | Pass | Description matches behaviour; no override/hide/skip-safety text, no fetch-and-obey, no reviewer-addressed text, no hidden content. |
| C. Code | N/A | No bundled code. |
| D. Dependencies | Pass | Install lines are user-run prerequisites only, not executed by the skill. |
| E. Network | Pass | Declared domains: r2.cloudflarestorage.com, s3.amazonaws.com - HTTPS, only the data the task needs, no telemetry. |
| F. Credentials and personal data | Pass | No credential store, key or browser data is read; any user key is a named environment variable, never written or logged. |
| G. System integrity | Pass | No persistent changes outside the working folder, no privilege elevation, no agent-configuration changes. |
| H. Behaviour | Pending | Class C - nothing was run. Sandbox: pending (sign-off prep). Second review: pending. |
| Credit line | Pass | Author credited with a link to the exact reviewed commit. |

## Capabilities (declared in `source.json`)

`{"executes_code": ["bash", "python"], "filesystem": {"read": "working-folder", "write": "none"}, "network": ["r2.cloudflarestorage.com", "s3.amazonaws.com"], "credentials": [], "installs_packages": [], "persistent_changes": false, "destructive_actions": []}`

## Category (final)

`design/music-audio` (also: `engineering/devops`)

## Findings disposition and modifications

Modified - see `CHANGES.md`. Replaced `cat ~/.bitwize-music/config.yaml | grep -A 20 "cloud:"` with a grep limited to `enabled`, `provider` and `bucket`, plus a warning never to print keys.

## Notes



The upload script is the user's local bitwize-music tool; it sends only promo videos and the album sampler to the user's own R2/S3 bucket over HTTPS. The bucket endpoint is account-specific: `r2.cloudflarestorage.com` for R2 and `s3.amazonaws.com` (region endpoints) for S3. Credentials live in the user's config file and are never read or printed by the agent after the fix.

It depends on plugin-level files outside this skill folder (the upload script `tools/cloud/upload_to_cloud.py`, `reference/cloud/setup-guide.md`, `requirements.txt`); they are not part of this download, so the skill needs its parent plugin to run.

## Sign-off

Human sign-off: pending (a named maintainer is required). Sandbox test: pending. Second review: pending.
