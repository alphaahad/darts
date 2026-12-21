#!/usr/bin/env python3
"""Check that every batch record is internally consistent.

Standard library only. For each candidates/batch-*/ folder:

- batch.json's candidate count matches the number of candidate table rows in
  README.md;
- every candidate id is accounted for: a folder under skills/, a review folder
  under reviews/, a record in reviews/rejected/, or a mention in the batch README
  (for skills dropped before a review record was kept).

    python scripts/check_batch_records.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def candidate_ids(batch: dict) -> list[str]:
    out = []
    for c in batch.get("candidates", []):
        sid = c.get("dir_name") or c.get("skill_id") or c.get("id")
        if sid:
            out.append(sid)
    return out


def main() -> int:
    failed = 0
    for folder in sorted((ROOT / "candidates").glob("batch-*")):
        bj = folder / "batch.json"
        rm = folder / "README.md"
        if not bj.is_file() or not rm.is_file():
            print(f"{folder.name}: missing batch.json or README.md")
            failed += 1
            continue
        data = json.loads(bj.read_text(encoding="utf-8"))
        batch = data if isinstance(data, dict) else {"candidates": data}
        ids = candidate_ids(batch)
        readme = rm.read_text(encoding="utf-8")
        rows = len(re.findall(r"^\|\s*\d+\s*\|", readme, re.M))
        declared = batch.get("count")
        problems = []
        if declared is not None and declared != len(ids):
            problems.append(f"batch.json count {declared} != {len(ids)} candidates")
        if rows != len(ids):
            problems.append(f"README has {rows} candidate rows, batch.json has {len(ids)}")
        for sid in ids:
            if not ((ROOT / "skills" / sid / "source.json").is_file()
                    or (ROOT / "reviews" / sid).is_dir()
                    or (ROOT / "reviews" / "rejected" / f"{sid}.md").is_file()
                    or sid in readme):
                problems.append(f"candidate not accounted for: {sid}")
        if problems:
            failed += 1
            print(f"{folder.name}:")
            for p in problems[:20]:
                print("  " + p)
    if failed:
        print(f"{failed} batch record(s) failed")
        return 1
    print("all batch records consistent")
    return 0


if __name__ == "__main__":
    sys.exit(main())
