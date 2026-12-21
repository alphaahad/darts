# Review checklist: `db-load-git`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/arman-kudaibergenov/1c-ai-development-kit @ `92d389edfb7a13c0799065e3865b9488ce019f2d` (path `.claude/skills/db-load-git`)
- **Content SHA-256:** `dd9806b20e1b33995d3c7b1be455951185e345faf15e63b1a7f4392ef4e85f3e`
- **Risk class:** n/a (not hosted)
- **Verdict:** **Dropped** - provenance: script copied from Nikolay-Shirokov/cc-1c-skills

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 661 lines | yes |
| `scripts/db-load-git.ps1` | 352 lines | yes |
| `SKILL.md` | 113 lines | yes |

## Automated scan

Scanner: 0 hard failures, 1 soft hits.
- `R16` shell-pattern at `scripts/db-load-git.ps1:350`: recursive delete: Remove-Item -Path $tempDir -Recurse -Force -ErrorAction SilentlyContinue

## Findings disposition

`scripts/db-load-git.ps1` carries `# Source: https://github.com/Nikolay-Shirokov/cc-1c-skills`: code from another author's repository, redistributed under this repo's AGPL-3.0 without credit or the original licence. Per AGENTS.md, take it from the original author. Content notes: Class B PowerShell driving 1cv8.exe and git; R16 soft hit is a temp-dir cleanup. Not hosted.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
