#!/usr/bin/env python3
"""Check that every approved skill has its review records on disk.

Standard library only. For each skills/*/source.json with
review.status == "approved" this requires:

- review.checklist and review.scan_report are set and the files exist;
- for risk_class "B" or "C", review.sandbox_report is set and the file exists.

Paths in source.json are relative to the repository root.

    python scripts/check_review_records.py                    # every skill record
    python scripts/check_review_records.py skills/pdf/source.json [...]

Exit code 1 if any approved record is missing a review file.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = ("checklist", "scan_report")
SANDBOXED_CLASSES = ("B", "C")


def check_path(review: dict, key: str, problems: list[str]) -> None:
    value = review.get(key)
    if not value:
        problems.append(f"review.{key} is null")
    elif not (ROOT / value).is_file():
        problems.append(f"review.{key} file missing: {value}")


def main() -> int:
    targets = [Path(a) for a in sys.argv[1:]] or sorted((ROOT / "skills").glob("*/source.json"))
    if not targets:
        print("no source.json files found", file=sys.stderr)
        return 2

    approved = 0
    failed = 0
    for file in targets:
        rel = file.relative_to(ROOT) if file.is_relative_to(ROOT) else file
        try:
            record = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            print(f"{rel}: invalid JSON: {exc}")
            failed += 1
            continue
        review = record.get("review") or {}
        if review.get("status") != "approved":
            continue
        approved += 1

        problems: list[str] = []
        for key in REQUIRED:
            check_path(review, key, problems)
        risk = record.get("risk_class")
        if risk in SANDBOXED_CLASSES:
            check_path(review, "sandbox_report", problems)

        if problems:
            failed += 1
            print(f"{rel}: {len(problems)} problem(s) (risk_class {risk})")
            for problem in problems:
                print(f"  {problem}")

    print(f"{failed} offender(s); {approved} approved record(s) checked")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
