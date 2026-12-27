#!/usr/bin/env python3
"""Check approved skills whose review.next_review_due is past due or due within 30 days.

Usage:
    python scripts/check_stale_reviews.py
    python scripts/check_stale_reviews.py --json   # JSON output
    python scripts/check_stale_reviews.py --check  # exit 0 if clean, 1 if stale

Flags:
    --json:  output a JSON list instead of human-readable summary.
    --check: exit code 0 if no stale/reviews-due, 1 if any found.
             (safe to use in CI: --check --json for purely CI-consumable result).
    --dir:   path to skill root directory (default: ./skills)
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timedelta

SIXTY_DAYS_AGO = (datetime.now() - timedelta(days=60)).date()
THIRTY_DAYS_FROM_NOW = (datetime.now() + timedelta(days=30)).date()


def parse_due(due_str: str) -> datetime.date:
    """Due date expected in YYYY-MM-DD format."""
    return datetime.strptime(due_str, "%Y-%m-%d").date()


def scan(skills_dir: str = "skills") -> dict:
    """Scan all skills under skills_dir and return counts/category lists."""
    past_due = []
    due_soon = []
    total_approved = 0

    for root, dirs, files in os.walk(skills_dir):
        for d in dirs:
            sid = d
            sj_path = os.path.join(root, d, "source.json")
            if not os.path.isfile(sj_path):
                continue
            try:
                with open(sj_path, encoding="utf-8") as f:
                    s = json.load(f)
            except Exception:
                continue
            review = s.get("review", {})
            status = review.get("status", "")
            if status != "approved":
                continue
            total_approved += 1
            due_str = review.get("next_review_due")
            if not due_str:
                continue
            try:
                due_date = parse_due(due_str)
            except ValueError:
                continue
            if due_date < SIXTY_DAYS_AGO:
                past_due.append({sid: due_str})
            elif due_date <= THIRTY_DAYS_FROM_NOW:
                due_soon.append({sid: due_str})

    return {
        "total_approved": total_approved,
        "past_due": past_due,
        "due_soon": due_soon,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Check stale/overdue skill reviews")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    parser.add_argument("--check", action="store_true", help="Exit 0 if clean, 1 if stale found")
    parser.add_argument("--dir", default="skills", help="Path to skill root directory (default: ./skills)")
    args = parser.parse_args()

    data = scan(args.dir)

    if args.json:
        out = {
            "total_approved": data["total_approved"],
            "past_due_count": len(data["past_due"]),
            "due_soon_count": len(data["due_soon"]),
            "past_due": data["past_due"],
            "due_soon": data["due_soon"],
        }
        print(json.dumps(out, indent=2))
    else:
        print(f"Total approved: {data['total_approved']}")
        if data["past_due"]:
            print(f"Past due (>60 days ago): {len(data['past_due'])}")
            for item in data["past_due"]:
                sid, d = list(item.items())[0]
                print(f"  - {sid} (due {d})")
        if data["due_soon"]:
            print(f"Due within 30 days: {len(data['due_soon'])}")
            for item in data["due_soon"]:
                sid, d = list(item.items())[0]
                print(f"  - {sid} (due {d})")
        if not data["past_due"] and not data["due_soon"]:
            print("No stale or due-reviews skills found.")

    if args.check:
        if data["past_due"] or data["due_soon"]:
            sys.exit(1)
        else:
            sys.exit(0)


if __name__ == "__main__":
    main()
