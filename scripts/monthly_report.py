#!/usr/bin/env python3
"""Generate a concise markdown status report for the Darts skill collection.

Usage:
    python scripts/monthly_report.py
    python scripts/monthly_report.py --out <path>   # write to file instead of stdout
    python scripts/monthly_report.py --dir <path>  # scan different skill root

Output includes:
- Approved counts by risk class (A / B / C) and market segment
- Awaiting-sign-off queue sizes (A / B / C)
- Rejection count
- Skills due for re-review within 30 days (from check_stale_reviews logic)
- Number of approved kits and their segments
- Signature coverage (registry skills with valid content_sha256 / signatures)
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter, defaultdict
from datetime import datetime, timedelta

# Ensure sibling scripts are importable
_SCRIPTS_DIR = os.path.join(os.getcwd(), "scripts")
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)

from check_stale_reviews import scan


def count_by(items: list[str], default: str = "unknown") -> dict[str, int]:
    c = Counter(items)
    return {k: c[k] for k in set(c) | {default}}


def _risk_class_from_source(s: dict) -> str:
    """Extract risk_class from source dict, returning actual value or 'unknown'."""
    rc = s.get("risk_class")
    if rc and rc in ("A", "B", "C"):
        return rc
    return "unknown"


def monthly_report(skills_dir: str = "skills", out_path: str | None = None) -> str:
    """Return the markdown report string (write to out_path if given)."""

    # --- Approved skills breakdown ---
    risk_classes: list[str] = []
    markets: list[str] = []
    awaiting_by_risk: dict[str, int] = {"A": 0, "B": 0, "C": 0}
    awaiting_by_market: dict[str, int] = Counter()
    rejection_count = 0

    for root, dirs, files in os.walk(skills_dir):
        for d in dirs:
            sj_path = os.path.join(root, d, "source.json")
            if not os.path.isfile(sj_path):
                continue
            try:
                with open(sj_path, encoding="utf-8") as f:
                    s = json.load(f)
            except Exception:
                continue
            status = s.get("review", {}).get("status", "")
            if status == "approved":
                rc = _risk_class_from_source(s)
                mk = s.get("categories", {}).get("primary", "other")
                risk_classes.append(rc)
                markets.append(mk)
                if rc in awaiting_by_risk:
                    awaiting_by_risk[rc] += 1
                awaiting_by_market[mk] += 1
            elif status == "rejected":
                rejection_count += 1

    # --- Awaiting-sign-off queue (skills not approved) ---
    awaiting_risk: dict[str, int] = {"A": 0, "B": 0, "C": 0}
    awaiting_market: dict[str, int] = Counter()
    for root, dirs, files in os.walk(skills_dir):
        for d in dirs:
            sj_path = os.path.join(root, d, "source.json")
            if not os.path.isfile(sj_path):
                continue
            try:
                with open(sj_path, encoding="utf-8") as f:
                    s = json.load(f)
            except Exception:
                continue
            status = s.get("review", {}).get("status", "")
            if status == "awaiting-sign-off":
                rc = _risk_class_from_source(s)
                mk = s.get("categories", {}).get("primary", "other")
                if rc in awaiting_risk:
                    awaiting_risk[rc] += 1
                else:
                    awaiting_risk["unknown"] = awaiting_risk.get("unknown", 0) + 1
                awaiting_market[mk] += 1

    awaiting_total = sum(awaiting_risk.values())

    # --- Stale / due-reviews ---
    stale_data = scan(skills_dir=skills_dir)
    past_due_count = len(stale_data["past_due"])
    due_soon_count = len(stale_data["due_soon"])

    # --- Kits ---
    kit_count = 0
    kit_segments: list[str] = []
    kits_dir = os.path.join(os.getcwd(), "kits")
    if os.path.isdir(kits_dir):
        for kf in os.listdir(kits_dir):
            if kf.endswith(".json"):
                try:
                    with open(os.path.join(kits_dir, kf), encoding="utf-8") as f:
                        k = json.load(f)
                    kit_count += 1
                    seg = k.get("segment", "unknown")
                    kit_segments.append(seg)
                except Exception:
                    pass

    # --- Signature coverage ---
    sig_coverage = 0
    reg_path = os.path.join("signatures", "registry.json")
    sig_path = os.path.join("keys", "darts-public-key.json")
    if os.path.isfile(reg_path) and os.path.isfile(sig_path):
        try:
            with open(reg_path, encoding="utf-8") as f:
                reg = json.load(f)
            with open(sig_path, encoding="utf-8") as f:
                sig = json.load(f)
            reg_skills = reg.get("skills", {})
            has_hash = sum(1 for s in reg_skills.values() if s.get("content_sha256"))
            sig_coverage = has_hash
        except Exception:
            sig_coverage = 0

    # --- Rejection count from reviews/rejected/*.md ---
    rejected_dir = os.path.join(os.getcwd(), "reviews", "rejected")
    additional_rejection_count = 0
    if os.path.isdir(rejected_dir):
        for rf in os.listdir(rejected_dir):
            if rf.endswith(".md"):
                additional_rejection_count += 1
    rejection_count = additional_rejection_count

    lines = []

    lines.append("# Darts Monthly Report")
    lines.append(f"*Generated {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}*")
    lines.append("")

    # Approved by risk class
    lines.append("## Approved by risk class")
    rc_breakdown = count_by(risk_classes, "unknown")
    for rc in ["A", "B", "C", "unknown"]:
        n = rc_breakdown.get(rc, 0)
        lines.append(f"- **{rc}**: {n}")
    lines.append("")

    # Approved by market
    lines.append("## Approved by market segment")
    mk_breakdown = count_by(markets)
    for mk in sorted(mk_breakdown):
        lines.append(f"- **{mk}**: {mk_breakdown[mk]}")
    lines.append("")

    # Awaiting queue
    lines.append("## Awaiting-sign-off queue")
    for rc in ["A", "B", "C", "unknown"]:
        lines.append(f"- **{rc}**: {awaiting_risk.get(rc, 0)}")
    lines.append(f"- **Total**: {awaiting_total}")
    lines.append("")

    # Markets breakdown for awaiting
    if awaiting_market:
        lines.append("- **By market**:")
        for mk in sorted(awaiting_market):
            lines.append(f"  - {mk}: {awaiting_market[mk]}")
    lines.append("")

    # Rejections
    lines.append("## Rejections")
    lines.append(f"- **Total rejected**: {rejection_count}")
    lines.append("")

    # Due re-reviews
    lines.append("## Due re-reviews")
    lines.append(f"- **Past due** (>60 days): {past_due_count}")
    lines.append(f"- **Due within 30 days**: {due_soon_count}")
    lines.append("")

    # Kits
    lines.append("## Approved kits")
    lines.append(f"- **Kit count**: {kit_count}")
    seg_counts = count_by(kit_segments)
    for seg in sorted(seg_counts):
        lines.append(f"  - **{seg}**: {seg_counts[seg]} kit(s)")
    lines.append("")

    # Signature coverage
    lines.append("## Signature coverage")
    lines.append(f"- **Registry skills with content_sha256**: {sig_coverage}")
    lines.append(f"- **Public key**: darts-public-key.json present: {os.path.isfile(os.path.join('keys', 'darts-public-key.json'))}")
    lines.append("")

    markdown = "\n".join(lines) + "\n"

    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(markdown)
    else:
        print(markdown)

    return markdown


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate monthly Darts status report")
    parser.add_argument("--out", metavar="PATH", help="Write report to file instead of stdout")
    parser.add_argument("--dir", default="skills", help="Path to skill root directory (default: ./skills)")
    args = parser.parse_args()
    monthly_report(skills_dir=args.dir, out_path=args.out)


if __name__ == "__main__":
    main()