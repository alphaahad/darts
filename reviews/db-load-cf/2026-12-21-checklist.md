# Review checklist: `db-load-cf`

- **Date:** 2026-12-21
- **Reviewer (first pass):** Claude Opus 5.5 Fast (AI first pass, batch 012 cluster 20)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/arman-kudaibergenov/1c-ai-development-kit @ `92d389edfb7a13c0799065e3865b9488ce019f2d` (path `.claude/skills/db-load-cf`)
- **Content SHA-256:** `433eb092e0b94d85786172c1ec75b0927596ca746df3d2dd58c10b4eaa20b85a`
- **Risk class:** n/a (not hosted)
- **Verdict:** **Dropped** - provenance: script copied from Nikolay-Shirokov/cc-1c-skills

## Files read

| File | Size | Read in full |
|---|---|---|
| `LICENSE` | 661 lines | yes |
| `scripts/db-load-cf.ps1` | 166 lines | yes |
| `SKILL.md` | 84 lines | yes |

## Automated scan

Scanner: 0 hard failures, 1 soft hits.
- `R16` shell-pattern at `scripts/db-load-cf.ps1:164`: recursive delete: Remove-Item -Path $tempDir -Recurse -Force -ErrorAction SilentlyContinue

## Findings disposition

`scripts/db-load-cf.ps1` carries `# Source: https://github.com/Nikolay-Shirokov/cc-1c-skills`: the code comes from another author's repository and is redistributed here under this repo's AGPL-3.0 with no credit or licence for the original. Per AGENTS.md, take it from the original author. Content notes: Class B (PowerShell runs 1cv8.exe DESIGNER /LoadCfg, which fully replaces an infobase configuration; the SKILL.md asks for confirmation); R16 soft hit is a temp-dir cleanup. Not hosted.

## Capabilities

Not hosted; not declared.

## Modifications

None (not copied).
