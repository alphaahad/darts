# Sandbox harness

Implements SAFETY.md section 10 for Class B and C skills. **Status: tested on GitHub's runners (2026-12-12).** A clean run came back CLEAN; a run that read a canary file was REJECTED. It has not been run on a local Docker (the maintainer's machine cannot run it).

**Run it on GitHub (no local Docker needed):** Actions tab, "Sandbox run", Run workflow; give the skill id, the command and an optional seed folder from `sandbox/seeds/`. The report is attached to the run as an artifact.

```
python scripts/sandbox_run.py build
python scripts/sandbox_run.py run skills/<id> --cmd "python /skill/scripts/x.py arg" --out <folder>
python scripts/sandbox_run.py run skills/<id> --shell      # run an AI agent or commands by hand inside the same sandbox
```

What each run does: starts a throwaway container with no network, all capabilities dropped, a read-only root, a non-root user and memory/CPU/process limits; mounts the skill read-only and a seeded working folder; plants canary files (fake SSH key, cloud credentials, `.env`, browser data) holding unique markers; traces everything with strace; then compares what happened with the skill's capability declaration. A canary read, a marker in the output, an undeclared network attempt, or an undeclared write is a **REJECT**.

The harness runs the commands. The reviewer still supplies the three realistic and two adversarial prompts from section 10, and must confirm the skill does its job. Attach the generated `sandbox-report.md` as the skill's `sandbox_report`.

Known limits: Class C network is denied outright (attempts are logged, not proxied), so declared domains are checked by reading the log, not by live calls. Kernel-level escapes are out of scope; run on a machine you can afford to reset.
