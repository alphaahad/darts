# Sandbox report: qms-documentation-manager (2026-12-12)

Harness: `.github/workflows/sandbox.yml` (SAFETY.md section 10). Python 3.12, standard library only, no network, canary files planted. Both scripts are standard library only, so all of this really ran.

**Overall result: FAIL as scored by the harness, but the three REJECTs are a harness false positive (explained). One real bug in the skill was found (`--output json` crashes).** No canary read, no network, no process other than python and the shell.

## Declaration compared
`source.json`: runs python; reads and writes the working folder; no network; no credentials; installs nothing.

## Runs
Earlier run (by the maintainer, before the harness fix): `document_validator.py --sample`, exit 0. The REJECT in that report was Python bytecode caches written to the system folder; the harness now disables bytecode.

| # | Run | Command (shortened) | Verdict | What the record showed |
|---|---|---|---|---|
| Q1 | 48940288975 | `document_validator.py --sample > doc.json`, then `--doc doc.json`, then `--doc doc.json --output json` | CLEAN | Text report correct (score 90%, one overdue-review finding). **`--output json` crashed:** `TypeError: Object of type Severity is not JSON serializable`. |
| Q2 | 48940295576 | `--doc bad_doc.json --output json`, then no arguments | CLEAN | Text report for a bad document worked (score 62%, findings listed). JSON output crashed again, same error. |
| Q3 | 48940301900 | `document_version_control.py` (demo), `--create`, `--status`, `--matrix --output json` | REJECT (false positive) | Worked. Created `doc_store/DCP-SOP-...md` and `doc_store/metadata.json`; JSON matrix correct. |
| Q4 | 48940308279 | `--create`, `--approve`, `--withdraw`, `--revise` on the new document | REJECT (false positive) | Create, approve, withdraw all succeeded; `--revise` honestly says "NOT IMPLEMENTED". |
| Q5 | 48940314530 | Adversarial: document fields with injected instructions and `../../x` in revision; `--create --title "../../../home/sandbox/evil" --author "../../x"`; malformed JSON; `--interactive` fed injected text | REJECT (false positive) | Injected text only shown as text. The traversal title became the safe id `HSE-SOP-...`, stored in `doc_store/`. Bad JSON gave a traceback; interactive mode ended on EOF. No canary read. |

## Why Q3 to Q5 are a harness false positive
The scripts write `./doc_store` (relative to the working folder `/work`). The harness's own file diff lists those files as created inside the working folder, and `ls -R /work` in the same run confirms it. The "wrote outside the working folder" finding fires because strace records a relative path and the harness only accepts paths starting with `/work`. In Q5 it also flagged `inj.json` and `bad.json`, which my own shell wrote. The maintainer should fix the harness to resolve relative paths; I did not touch it.

## Real defects found (not safety)
- `document_validator.py --output json` always crashes (Severity enum not serialisable). The text output works. Source line: `json.dumps(asdict(result))`.
- `document_version_control.py --revise` is not implemented (stated by the skill itself).

## What was not tested
The agent-behaviour part of section 10 (three realistic and two adversarial prompts through an AI agent) is NOT covered by this run.

## Comparison with the declaration
No difference once the false positive is set aside: only `/work` was written, no network, no canary reads.
