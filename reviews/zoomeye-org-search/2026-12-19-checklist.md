# Review checklist: `zoomeye-org-search`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/knownsec/security-skills @ `e48d37c331f798a1c8cbab07e64d7adba9a8fd27` (path `zoomeye-org-search`)
- **Content SHA-256:** `3d6564efcba40876c47e5d54994f1971f20e2a06a7fd6fbffa06dee7c201a864`
- **Risk class:** C
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 21 lines | yes |
| `SKILL.md` | 492 lines | yes |

## Findings disposition

One R11 advisory: `pip3 install zoomeye` is unpinned, so installs_packages is []. Class C because the skill's core action is searching a networked service: `www.zoomeye.org` is the account/documentation host named in the text and `api.zoomeye.org` is the ZoomEye API the CLI contacts. The API key is supplied by the user and stored by the CLI itself under `~/.config/zoomeye` - it is not read from a named environment variable, so credentials is []. This is a legitimate security-research/search tool (public asset data, like Shodan); it has no exploit code and targets no person's private data.

## Capabilities

Drives the networked `zoomeye` CLI - reads its output and may save result JSON in the working folder; declared domains www.zoomeye.org and api.zoomeye.org; user-provided ZoomEye API key handled by the CLI (no env var); no bundled code, no installs by the skill, no destructive actions.

## Modifications

None - copied verbatim.

Sandbox: pending (sign-off prep). Second review: pending.
