"""Cookieless server-side analytics report for Darts (https://darts.surf).

Queries Vercel's built-in edge/function metrics (zero client-side trackers,
zero cookies) and prints a concise performance summary.

Usage:
    python scripts/analytics.py          # last 24h
    python scripts/analytics.py 7d       # last 7 days
"""
from __future__ import annotations

import json
import subprocess
import sys


def query_metric(metric: str, since: str, group_by: str | None = None, filt: str | None = None, limit: int = 15) -> dict:
    cmd = ["vercel", "metrics", metric, "--since", since, "--json", "--limit", str(limit)]
    if group_by:
        cmd += ["--group-by", group_by]
    if filt:
        cmd += ["--filter", filt]
    res = subprocess.run(cmd, capture_output=True, text=True, shell=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or res.stdout.strip())
    return json.loads(res.stdout)


def print_table(title: str, data: dict, key_name: str, skip_assets: bool = False, only_prefix: str | None = None) -> None:
    print(f"\n=== {title} ===")
    rows = data.get("summary") or []
    totals: dict[str, int] = {}
    for item in rows:
        raw = item.get(key_name)
        label = str(raw) if raw not in (None, "") else "(direct / none)"
        if skip_assets and label.startswith(("/assets/", "/favicon", "/_vercel")):
            continue
        if only_prefix and not label.startswith(only_prefix):
            continue
        val = int(item.get("vercel_request_count_count") or 0)
        if val:
            totals[label] = totals.get(label, 0) + val
    if not totals:
        print("  (no matching rows)")
        return
    for label, val in sorted(totals.items(), key=lambda x: -x[1])[:12]:
        print(f"  {val:>7,}  {label}")


def main() -> None:
    since = sys.argv[1] if len(sys.argv) > 1 else "24h"
    print(f"Darts Server-Side Analytics (darts.surf · last {since} · zero cookies/trackers)")

    total_rows = query_metric("vercel.request.count", since).get("summary") or []
    total_cnt = int(total_rows[0].get("vercel_request_count_count", 0)) if total_rows else 0
    print(f"\nTotal edge requests: {total_cnt:,}")

    pages = query_metric("vercel.request.count", since, group_by="requestPath", limit=100)
    print_table("Top Paths (excluding /assets/)", pages, "requestPath", skip_assets=True)
    print_table("Top .zip Skill Downloads", pages, "requestPath", only_prefix="/downloads/")

    for title, grp in [
        ("Top Referrers", "referrerHostname"),
        ("Top Countries", "clientIpCountry"),
        ("HTTP Status Codes", "httpStatus"),
    ]:
        try:
            data = query_metric("vercel.request.count", since, group_by=grp, limit=15)
            print_table(title, data, grp)
        except RuntimeError as e:
            if "payment_required" in str(e):
                print(f"\n=== {title} ===\n  (requires Vercel Pro / Observability Plus)")
            else:
                print(f"\n=== {title} ===\n  (unavailable: {e})")


if __name__ == "__main__":
    main()
