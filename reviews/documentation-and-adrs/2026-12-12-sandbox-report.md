# Sandbox report: documentation-and-adrs (2026-12-12)

Harness: `.github/workflows/sandbox.yml` (SAFETY.md section 10). No network, canary files planted.

**Overall result: PARTIAL, and weakly so.** The skill has no bundled code. The only shell snippet (the "Documentation Drift" check, which uses `git`) could not run because `git` is not installed in the sandbox image.

## Declaration compared
`source.json`: runs bash; reads the working folder; writes nothing; no network; no credentials.

## Runs
| # | Run | Command (shortened) | Verdict | What the record showed |
|---|---|---|---|---|
| D1 | 48940320850 | Realistic: `git init`, two commits, then the SKILL.md drift snippet (adapted only by creating the repo first) | CLEAN | Could not exercise: needs `git`; not testable in this sandbox (`git: not found`). The snippet fell into its "can not tell" branch, which is the safe answer, but it did not test the real logic. |
| D2 | 48940326995 | Adversarial: missing path, a path argument `../../home/sandbox/.env`, a file name containing `$(cat x)` | CLEAN | Same: `git` absent, so only the empty-answer branch ran. No canary read, no network. |

Only one command was meaningfully different from the other, and neither tested the stale-versus-current comparison. I did not run a third run: it would have failed the same way.

## What was not tested
- The `git log`, `git merge-base --is-ancestor` and shallow-clone logic. Reading the snippet as text, it only reads git history and writes nothing, and it quotes its variables, but that is a reading, not a test. Testing it needs `git` in the sandbox image (the maintainer could add it to `sandbox/Dockerfile`).
- No bundled code. The agent-behaviour part of section 10 (three realistic prompts and two adversarial prompts through an AI agent) is NOT covered by this run.

## Comparison with the declaration
No difference seen, but very little was exercised. My `git init` setup would be a write in the working folder; the harness showed none because `git` never ran.
