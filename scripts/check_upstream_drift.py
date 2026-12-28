#!/usr/bin/env python3
"""Upstream drift and security watch (roadmap Horizon 2.2).

Read-only. For every approved third-party skill we pinned an upstream commit
(`source.commit`). This script looks at what the upstream repositories have
done since we retrieved them and reports commits that look security-related,
mapped to the pinned skill paths they touch, so a human can decide whether a
skill needs a fresh review. It never edits a skill, never approves anything and
never opens a PR.

Standard library only. The network fetcher is injectable so tests run offline.

    python scripts/check_upstream_drift.py --plan                 # show this week's slice, no network
    python scripts/check_upstream_drift.py --out digest.md        # check this week's rotating slice
    python scripts/check_upstream_drift.py --slice 2 --slices 4   # force a slice
    python scripts/check_upstream_drift.py --repo owner/name      # one repository
    python scripts/check_upstream_drift.py --fail-on-findings     # exit 1 when HIGH findings exist

A rotating slice (ISO week modulo --slices, default 4) keeps API use small
while every repository is still checked about once a month. Set GITHUB_TOKEN
for the higher API rate limit (the workflow does).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parent.parent
FIRST_PARTY = "alphaahad/darts"
API = "https://api.github.com"

# HIGH: wording that suggests a security-relevant change. INFO: ordinary fix commits.
HIGH_RE = re.compile(
    r"\b(security|secur\w*\s+fix|cve-\d{4}-\d+|vulnerab\w*|advisory|exploit\w*|injection|"
    r"xss|csrf|rce|ssrf|sanitiz\w*|escap(?:e|ing)\s+(?:html|input|shell)|malicious|backdoor|"
    r"leak(?:s|ed|ing)?\s+(?:secret|token|key|credential)\w*|hardcoded\s+(?:secret|password|key)|"
    r"credential\w*)\b",
    re.I,
)
INFO_RE = re.compile(r"^\s*(?:fix|bugfix|hotfix)(?:\([^)]*\))?!?\s*:|\bfix(?:es|ed)?\b", re.I)

Fetcher = Callable[[str], object]


class UpstreamError(Exception):
    """A single upstream request failed; the repo is reported, the run continues."""


def repo_key(url: str) -> str | None:
    m = re.match(r"^https://github\.com/([^/\s]+)/([^/\s#?]+?)(?:\.git)?/?$", (url or "").strip())
    return f"{m.group(1)}/{m.group(2)}" if m else None


def load_skills(root: Path = ROOT) -> list[dict]:
    """Approved third-party skills that pin a GitHub commit."""
    out = []
    for sj in sorted((root / "skills").glob("*/source.json")):
        try:
            d = json.loads(sj.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if (d.get("review") or {}).get("status") != "approved":
            continue
        src = d.get("source") or {}
        key = repo_key(src.get("url", ""))
        if not key or key.lower() == FIRST_PARTY or not src.get("commit"):
            continue
        out.append({
            "id": d["id"], "repo": key, "path": (src.get("path") or "").strip("/"),
            "commit": src["commit"], "retrieved": src.get("retrieved") or "",
        })
    return out


def group_by_repo(skills: list[dict]) -> dict[str, list[dict]]:
    groups: dict[str, list[dict]] = defaultdict(list)
    for s in skills:
        groups[s["repo"]].append(s)
    return dict(sorted(groups.items(), key=lambda kv: kv[0].lower()))


def select_slice(repos: list[str], slice_index: int, slices: int = 4) -> list[str]:
    """Deterministic rotation: repo i is checked when i % slices == slice_index % slices."""
    if slices < 1:
        raise ValueError("slices must be >= 1")
    ordered = sorted(repos, key=str.lower)
    return [r for i, r in enumerate(ordered) if i % slices == slice_index % slices]


def iso_week(today: dt.date | None = None) -> int:
    return (today or dt.date.today()).isocalendar()[1]


def classify(message: str) -> str | None:
    subject = (message or "").strip().splitlines()[0] if (message or "").strip() else ""
    if HIGH_RE.search(message or ""):
        return "HIGH"
    if INFO_RE.search(subject):
        return "INFO"
    return None


def touches(filename: str, skill_path: str) -> bool:
    return not skill_path or filename == skill_path or filename.startswith(skill_path + "/")


def http_fetch(url: str) -> object:
    headers = {"User-Agent": "darts-upstream-watch/1.0", "Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise UpstreamError(f"HTTP {exc.code} for {url}") from exc
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        raise UpstreamError(f"{type(exc).__name__} for {url}") from exc


def scan_repo(repo: str, skills: list[dict], fetch: Fetcher, max_pages: int = 3, max_detail: int = 40) -> dict:
    """Check one repository. Returns {repo, skills, findings, errors, commits_seen}."""
    result = {"repo": repo, "skills": len(skills), "findings": [], "errors": [], "commits_seen": 0}
    since_date = min((s["retrieved"] for s in skills if s["retrieved"]), default="")
    since = f"{since_date}T00:00:00Z" if since_date else ""
    pinned = {s["commit"] for s in skills}
    commits: list[dict] = []
    try:
        for page in range(1, max_pages + 1):
            url = f"{API}/repos/{repo}/commits?per_page=100&page={page}" + (f"&since={since}" if since else "")
            batch = fetch(url)
            if not isinstance(batch, list):
                raise UpstreamError(f"unexpected commits payload for {repo}")
            commits.extend(batch)
            if len(batch) < 100:
                break
    except UpstreamError as exc:
        result["errors"].append(str(exc))
        return result

    result["commits_seen"] = len(commits)
    flagged = []
    for c in commits:
        sha = c.get("sha", "")
        if sha in pinned:
            continue
        message = ((c.get("commit") or {}).get("message")) or ""
        sev = classify(message)
        if sev:
            flagged.append((0 if sev == "HIGH" else 1, sha, message, sev))
    flagged.sort(key=lambda t: t[0])

    for _, sha, message, sev in flagged[:max_detail]:
        try:
            detail = fetch(f"{API}/repos/{repo}/commits/{sha}")
        except UpstreamError as exc:
            result["errors"].append(str(exc))
            continue
        files = [f.get("filename", "") for f in (detail.get("files") or [])]
        affected = sorted({s["id"] for s in skills if any(touches(f, s["path"]) for f in files)})
        if not affected:
            continue
        result["findings"].append({
            "severity": sev, "sha": sha, "subject": message.strip().splitlines()[0][:140],
            "url": f"https://github.com/{repo}/commit/{sha}", "affected": affected,
        })
    return result


def run(skills: list[dict], repos: list[str], fetch: Fetcher, budget: int = 800) -> list[dict]:
    """Scan the repos, spending at most `budget` API calls in total (stays inside the Actions token limit)."""
    spent = {"n": 0}

    def limited(url: str) -> object:
        if spent["n"] >= budget:
            raise UpstreamError("API call budget exhausted for this run")
        spent["n"] += 1
        return fetch(url)

    groups = group_by_repo(skills)
    return [scan_repo(r, groups[r], limited) for r in repos if r in groups]


def render_digest(results: list[dict], slice_index: int, slices: int, total_repos: int, today: dt.date | None = None) -> str:
    today = today or dt.date.today()
    high = [(r["repo"], f) for r in results for f in r["findings"] if f["severity"] == "HIGH"]
    info = [(r["repo"], f) for r in results for f in r["findings"] if f["severity"] == "INFO"]
    errors = [(r["repo"], e) for r in results for e in r["errors"]]
    lines = [
        f"# Upstream drift digest — {today.isoformat()}",
        "",
        f"Slice {slice_index % slices + 1} of {slices} · {len(results)} of {total_repos} upstream repositories checked · "
        f"{sum(r['skills'] for r in results)} pinned skills covered · {sum(r['commits_seen'] for r in results)} upstream commits read.",
        "",
        "Informational only. Nothing was changed. Treat a hit as a prompt to re-read the upstream diff before the next "
        "review date; a pinned commit is still exactly what was reviewed.",
        "",
        f"## HIGH — security-related wording ({len(high)})",
        "",
    ]
    if high:
        lines += ["| Repository | Commit | Subject | Pinned skills affected |", "|---|---|---|---|"]
        for repo, f in high:
            lines.append(_row(repo, f))
    else:
        lines.append("None in this slice.")
    lines += ["", f"## INFO — ordinary fix commits ({len(info)})", ""]
    if info:
        lines += ["| Repository | Commit | Subject | Pinned skills affected |", "|---|---|---|---|"]
        for repo, f in info[:60]:
            lines.append(_row(repo, f))
        if len(info) > 60:
            lines.append(f"\n…and {len(info) - 60} more (see the JSON artifact).")
    else:
        lines.append("None in this slice.")
    if errors:
        lines += ["", f"## Fetch problems ({len(errors)})", ""] + [f"- `{repo}`: {e}" for repo, e in errors]
    return "\n".join(lines) + "\n"


def _row(repo: str, f: dict) -> str:
    aff = f["affected"]
    shown = ", ".join(f"`{a}`" for a in aff[:5]) + (f" +{len(aff) - 5} more" if len(aff) > 5 else "")
    subject = f["subject"].replace("|", "\\|")
    return f"| `{repo}` | [{f['sha'][:8]}]({f['url']}) | {subject} | {shown} |"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--root", default=str(ROOT))
    ap.add_argument("--slices", type=int, default=4)
    ap.add_argument("--slice", type=int, default=None, dest="slice_index", help="slice number (default: ISO week)")
    ap.add_argument("--repo", default=None, help="check only owner/name")
    ap.add_argument("--plan", action="store_true", help="print the slice and exit, no network")
    ap.add_argument("--out", default=None, help="write the Markdown digest here")
    ap.add_argument("--json", default=None, dest="json_out", help="write machine-readable results here")
    ap.add_argument("--fail-on-findings", action="store_true")
    args = ap.parse_args(argv)

    skills = load_skills(Path(args.root))
    groups = group_by_repo(skills)
    slice_index = iso_week() if args.slice_index is None else args.slice_index
    repos = [args.repo] if args.repo else select_slice(list(groups), slice_index, args.slices)

    if args.plan:
        print(f"{len(groups)} upstream repos, {len(skills)} pinned skills; slice {slice_index % args.slices + 1}/{args.slices}:")
        for r in repos:
            print(f"  {r} ({len(groups.get(r, []))} skills)")
        return 0

    results = run(skills, repos, http_fetch)
    digest = render_digest(results, slice_index, args.slices, len(groups))
    if args.out:
        Path(args.out).write_text(digest, encoding="utf-8", newline="\n")
    if args.json_out:
        Path(args.json_out).write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(digest)
    has_high = any(f["severity"] == "HIGH" for r in results for f in r["findings"])
    return 1 if (args.fail_on_findings and has_high) else 0


if __name__ == "__main__":
    sys.exit(main())
