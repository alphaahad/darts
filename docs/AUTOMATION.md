# Darts Automation & Workflows

All GitHub Actions workflows run with least-privilege permissions and **never** self-approve a skill or auto-commit to `main`.

| Workflow | Trigger | Permissions | Purpose |
|---|---|---|---|
| `.github/workflows/checks.yml` | `push`, `pull_request`, `workflow_dispatch` | `contents: read` | Deterministic CI gate: compiles `scripts`/`api`/`cli`, validates all `source.json` schemas, review records, batch records, source concentration (`15%` cap), taxonomy, marketplace (`approved` only), content hashes, unit tests, RSA signatures, `FLOW.md`, `README.md`, and static site build. |
| `.github/workflows/sandbox.yml` | `workflow_dispatch` | `contents: read` | Runs Class B/C skills in an isolated sandbox container with canary files and network capture to produce `sandbox-report.md`. |
| `.github/workflows/monthly-monitor.yml` | Monthly cron (`0 2 1 * *`), `workflow_dispatch` | `contents: read`, `actions: read` | Runs `scripts/check_stale_reviews.py --json`, `scripts/monthly_report.py --out`, and `scripts/check_osv.py`; uploads report artifacts and step summary. |
| `.github/workflows/upstream-watch.yml` | Weekly cron (`0 3 * * 1`), `workflow_dispatch` | `contents: read` | Runs `scripts/check_upstream_drift.py` on a rotating weekly slice (1/4 of upstream repos per week, all repos monthly) to flag upstream `security`/`CVE`/`fix:` commits touching pinned skill paths. Read-only digest artifact. |
| `.github/workflows/pr-skill-triage.yml` | `pull_request` (skills, reviews, kits, schema, policy) | `contents: read`, `pull-requests: read` | Step 1 of PR triage: checks out trusted base scripts and PR head **as data only** (`persist-credentials: false`), runs `python3 -I base/scripts/pr_triage.py`, uploads `triage-comment.md` artifact. |
| `.github/workflows/pr-skill-triage-comment.yml` | `workflow_run` (`PR skill triage`) | `actions: read`, `pull-requests: write` | Step 2 of PR triage: never checks out PR code; downloads `triage-comment.md`, verifies marker & PR number, and posts/updates one sticky checklist comment. |
| `.github/workflows/scan-full.yml` | Manual `workflow_dispatch` only | `contents: read` | **Manual maintainer-only** full-repo scanner (never modified or triggered automatically). |

## Related scripts

- `scripts/check_upstream_drift.py` — read-only rotating upstream commit/security-wording watch (`--plan`, `--slice`, `--repo`, `--out`, `--json`).
- `scripts/pr_triage.py` — advisory community PR checklist generator (schema, hashes, scanner, risk class, licence, `CHANGES.md`, R23 wording, concentration, DCO sign-off, protected files).
- `scripts/check_stale_reviews.py` — checks past-due (`> 60` days) and upcoming (`<= 30` days) review dates.
- `scripts/monthly_report.py` — generates monthly registry and monitoring status report.
- `scripts/check_live_health.py` — verifies `/api/health`, `/api/v1`, and `/api/v1/skills` shapes offline or against `--url https://darts.surf`.
- `scripts/check_proof_counts.py` — verifies or regenerates `site/src/proof-counts.json` against `reviews/` (enforced in `checks.yml`).
