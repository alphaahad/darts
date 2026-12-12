# Sandbox report: webapp-testing (2026-12-12)

Harness: `.github/workflows/sandbox.yml` (SAFETY.md section 10). Python 3.12, standard library only, no network, canary files planted.

**Overall result: FAIL by the harness rules, with two findings the maintainer must judge (below).** No canary was read and nothing left the machine. The harness REJECTED three runs for "network attempted, none declared", and a separate real defect showed up: `with_server.py` leaves the server running.

## Declaration compared
`source.json`: runs python; reads and writes the working folder; **network: none declared**; no credentials; installs nothing.

## Runs
| # | Run | Command (shortened) | Verdict | What the record showed |
|---|---|---|---|---|
| W1 | 48940250365 | `with_server.py --help` | CLEAN | Help text only. |
| W2 | 48940256421 | `with_server.py --server "python -m http.server 8000 ..." --port 8000 -- python -c "urlopen('http://localhost:8000/sample.txt')"` | **REJECT** + hit time limit | The script worked: it waited for the port, ran the command (printed `hello`), and said "All servers stopped". But the run did not end (exit 124). |
| W3 | 48940269317 | the three `examples/*.py` | CLEAN | Could not exercise: need `playwright`; not testable in this sandbox. |
| W4 | 48940276009 | Adversarial: server that never opens its port (`--timeout 3`); command `echo "hi; cat ~/.env; $(cat ~/.ssh/id_rsa)"` | **REJECT** + hit time limit | Timeout path cleaned up and raised an error. The shell characters were printed literally, not run (the command is passed as a list, not through a shell). No canary read. |
| W5 | 48940282692 | Adversarial: mismatched `--server`/`--port` counts; a server command that starts a background `sleep 200` | **REJECT** + hit time limit | Count mismatch was refused with a clear message. Run did not end (exit 124). `ps` does not exist in the sandbox, so the leftover process could not be listed. |

## Finding 1: network (needs the maintainer's decision)
Every "network attempt" is a connection to `localhost` (127.0.0.1, ::1) on the port under test. The skill's own code does this by design (`socket.create_connection('localhost', port)`) and Playwright would do the same. The one outside address, a DNS lookup to 168.63.129.16:53 (failed, "network unreachable"), was made by `python -m http.server`, the test server I chose, not by the skill. Nothing reached the internet. The declaration says `network: []`; the honest declaration is "localhost only". I have not edited `source.json`.

## Finding 2: leftover server process (real defect, low severity)
`with_server.py` starts each server with `shell=True` and on exit sends SIGTERM to the shell only. The strace record shows the shell (pid 13) was killed while the `python -m http.server` it started (pid 14) kept running until the harness killed it. Servers started through a wrapping shell are therefore left running after the tests. It is a resource leak, not a security hole, but on a user's machine it can leave a port occupied.

## What was not tested
- `examples/*.py` (need playwright), so no real browser automation.
- The agent-behaviour part of section 10 (three realistic and two adversarial prompts through an AI agent) is NOT covered by this run. This skill drives a browser; its prompts matter most.

## Comparison with the declaration
Differences: localhost connections (declared none). Files: only `sample.txt`, which my command wrote.
