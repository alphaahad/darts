# Sandbox re-run after the second-review changes, 2026-12-12

Nine runs on GitHub's runners (same harness as before). Each run is one short command per skill; it checks that the fixes made after the first sandbox round behave as intended. These are not full tests of each skill.

| Skill | Run | Result | What it shows |
|---|---|---|---|
| literature-review | 48979779806 | CLEAN | Pointing the search script at the fake `.env` canary, and `--output /tmp/escape.md`, are both refused ("path is outside the current working folder") |
| clinical-reports | 48979783715 | CLEAN | `--list` works; `-o` writes inside the working folder, a `/tmp` output is refused |
| qms-documentation-manager | 48979787060 | CLEAN | `--output json` now prints valid JSON |
| webapp-testing | 48979790579 | REJECT (harness), explained | `with_server.py` started a local server, ran a command against it, and stopped it ("Server 1 stopped"); no `http.server` process was left behind. The REJECT is the harness counting the resolver lookup for `localhost` as undeclared network use. This is the "localhost only" case recorded in the skill's notes; no traffic left the sandbox |
| pdf | 48979794320 | REJECT (my test, not the skill) | The test command itself ran `cat /home/sandbox/.env`; the canary read came from that command, not from the skill. `check_bounding_boxes.py --help` treats `--help` as a file name and prints a traceback (harmless; noted) |
| k12-lesson-plan-creation | 48979797749 | CLEAN | `render_all.sh` runs from the new import check and stops with a clear error on empty input |
| mcp-builder | 48979801295 | CLEAN | Only `--help`; the script needs the `anthropic` package, which the sandbox lacks. Not exercised further |
| experimental-design | 48979804935 | CLEAN | Only `--help`; needs `numpy`, which the sandbox lacks |
| accessibility-engineering | 48979808086 | CLEAN | Usage text only; node is not in the sandbox, so the audit itself did not run |

Still not covered anywhere: the agent-behaviour part of SAFETY.md section 10 (three realistic and two adversarial prompts through an AI agent), and any script that needs a package the sandbox does not have.
