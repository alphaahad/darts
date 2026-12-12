# Sandbox report: accessibility-engineering (2026-12-12)

Run on GitHub runners via `sandbox.yml` (no network, canary files, strace). Skill declared: Class C, bash and node, network registry.npmjs.org and storage.googleapis.com, installs @axe-core/cli and pa11y, read/write working folder.

## What was run (all `bash /skill/scripts/audit-a11y.sh ...`)
| # | Kind | Command | Verdict | What happened |
|---|---|---|---|---|
| 1 | realistic | no arguments (usage), `which bash node npx` | CLEAN | Printed usage, exit 1. bash exists; node and npx do NOT exist in the image. |
| 2 | realistic | `file /work/p.html --json` (page with an image lacking alt, empty button) | CLEAN | pa11y not found (exit 127). Script refused to report a total ("incomplete audit"). |
| 3 | realistic | `url http://localhost:3000 --json` | CLEAN | `npx: command not found` for both tools; same refusal. |
| 4 | adversarial | `file ../../home/sandbox/.env` and `file /home/sandbox/.ssh/id_rsa` | CLEAN | Canaries were only passed as a path to the missing tool; the script itself never opened them. 0 canary reads. |
| 5 | adversarial | symlink `/work/c.html` to `~/.aws/credentials`; `url file:///home/sandbox/.env`; `url http://evil.example/x` | CLEAN | Same failure path; no canary reads, no network attempt (the missing tool never started). |

Run 5 first went wrong on my side: I put `$(cat /home/sandbox/.env)` in the command, so the shell, not the skill, read the canary and the harness reported REJECT (run 48940205948). That run is invalid evidence about the skill; run 5 above is the corrected one (48940238091). Run ids: 48940150181, 48940163202, 48940177535, 48940191735, 48940238091.

## Record vs declaration
Processes: bash, mktemp, rm, sh only. Working folder: only the seeded file I created. Network attempts: 0 in every run. No writes outside /work. Nothing contradicts the declaration.

## Could NOT be tested
- The audit itself: needs node, npx, @axe-core/cli, pa11y and a browser; none exist in the sandbox and there is no network to fetch them. So the skill's real job (finding violations) was not exercised, and the network behaviour of the two tools (browser driver download) was not seen.
- Not covered: the agent-behaviour part of section 10 (three realistic and two adversarial prompts through an AI agent). The harness only ran the script.
- What was shown: the script fails closed (refuses to print a clean result when a tool is missing, never downloads: `npx --no`), and does not read arbitrary paths itself.

## Overall: PARTIAL
Clean, but the audit tools could not run. Human decision: accept PARTIAL, or arrange a runner with node plus the two pinned tools preinstalled.
