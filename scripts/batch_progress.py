#!/usr/bin/env python3
"""Batch progress manifest ("launch didn't finish" guard).

A batch that is split into clusters writes candidates/<batch>/clusters.json
and then records each finished cluster in candidates/<batch>/clusters-done.json
with:

    python scripts/batch_progress.py mark batch-012 7
    python scripts/batch_progress.py check            # every batch with clusters
    python scripts/batch_progress.py check batch-012

check exits 1 if any cluster in clusters.json is missing from clusters-done.json,
so a batch cannot be marked complete after an interrupted run.
"""
from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def cluster_ids(path: Path) -> list[str]:
    data = json.loads(path.read_text(encoding="utf-8"))
    items = data.get("clusters", data) if isinstance(data, dict) else data
    return [str(c.get("cluster", i + 1)) for i, c in enumerate(items)]


def mark(batch: str, cluster: str) -> int:
    folder = ROOT / "candidates" / batch
    clusters = folder / "clusters.json"
    if not clusters.is_file():
        print(f"no clusters.json for {batch}", file=sys.stderr)
        return 2
    if cluster not in cluster_ids(clusters):
        print(f"unknown cluster {cluster} for {batch}", file=sys.stderr)
        return 2
    done_path = folder / "clusters-done.json"
    done = json.loads(done_path.read_text(encoding="utf-8")) if done_path.is_file() else {"batch": batch, "done": {}}
    done.setdefault("done", {})[cluster] = date.today().isoformat()
    done_path.write_text(json.dumps(done, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(f"marked {batch} cluster {cluster} done")
    return 0


def check(batches: list[str]) -> int:
    folders = [ROOT / "candidates" / b for b in batches] if batches else sorted((ROOT / "candidates").glob("batch-*"))
    failed = 0
    for folder in folders:
        clusters = folder / "clusters.json"
        if not clusters.is_file():
            continue
        need = cluster_ids(clusters)
        done_path = folder / "clusters-done.json"
        done = json.loads(done_path.read_text(encoding="utf-8")).get("done", {}) if done_path.is_file() else {}
        missing = [c for c in need if c not in done]
        if missing:
            failed += 1
            print(f"{folder.name}: clusters not marked done: {', '.join(missing)}")
    if failed:
        return 1
    print("all clustered batches complete")
    return 0


def main() -> int:
    args = sys.argv[1:]
    if args and args[0] == "mark" and len(args) == 3:
        return mark(args[1], args[2])
    if args and args[0] == "check":
        return check(args[1:])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
