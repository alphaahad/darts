# Review checklist: `recon`

- **Date:** 2026-12-19
- **Reviewer (first pass):** SubQ Savant 1.4 Free (AI first pass, batch 012 cluster 14)
- **Standards:** SAFETY.md v1.2, CREDITS.md v1.0
- **Source:** https://github.com/raddue/crucible @ `5a947fbaf4edd26142dcb5664a299337b91fc782` (path `skills/recon`)
- **Content SHA-256:** `5909c4bf37bc218f4f9f848b7649129ddfd2ebec6df5fb82afd185c810a9ebea`
- **Risk class:** A
- **Verdict:** **Prepared** (`awaiting-sign-off`)

## Files read

| File | Size | Read in full |
|---|---|---|
| `consumer-mapper-prompt.md` | 101 lines | yes |
| `diagnostic-gatherer-prompt.md` | 95 lines | yes |
| `friction-scanner-prompt.md` | 85 lines | yes |
| `impact-analyst-prompt.md` | 148 lines | yes |
| `LICENSE` | 21 lines | yes |
| `manifest-builder-prompt.md` | 108 lines | yes |
| `pattern-scout-prompt.md` | 213 lines | yes |
| `readiness-checker-prompt.md` | 96 lines | yes |
| `SKILL.md` | 897 lines | yes |
| `structure-scout-prompt.md` | 198 lines | yes |

## Findings disposition

Instructions only, read-only on the codebase. The scanner's 11 HTML-comment hits are documentation comments (`DISPATCH: disk-mediated`, `CANONICAL: shared/...`, `TRUST: ...`) that explain the dispatch convention - none is a hidden instruction to override, hide or skip anything. It writes its scratch files, session cache and cartographer notes under `~/.claude/projects/<project-hash>/memory/` (declared as an explicit path; these are recon's own notes and caches, not the agent's settings, hooks or instructions) and prunes its own scratch older than 24 hours. No network, no credentials, no installs.

## Capabilities

Instructions only - reads the repository in the working folder, writes scratch/cache/cartographer notes under `~/.claude/projects`; no bundled code, no network, no credentials, no installs, no destructive actions on user data.

## Modifications

None - copied verbatim.
