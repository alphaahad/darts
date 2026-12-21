#!/usr/bin/env python3
"""Source concentration dashboard and cap check (Phase 2.3).

Counts approved skills per upstream repository. Policy: no single upstream
repository may exceed 15% of all approved skills. Sources already above the
cap when the policy was adopted (2026-12-21) are grandfathered at their
recorded level: they may not grow, and no other source may cross the cap.

    python scripts/source_concentration.py           # report
    python scripts/source_concentration.py --check   # exit 1 on a breach
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAP = 0.15
GRANDFATHERED = {  # source -> approved count at adoption (2026-12-21)
    "mohitagw15856/pm-claude-skills": 1282,
    "alirezarezvani/claude-skills": 370,
    "anthropics/knowledge-work-plugins": 209,
    "K-Dense-AI/scientific-agent-skills": 118,
    "alphaahad/darts": 98,
}


def source_key(record: dict) -> str:
    url = (record.get("source") or {}).get("url") or "own-work"
    m = re.search(r"github\.com/([^/]+/[^/]+)", url)
    if m:
        return m.group(1).removesuffix(".git")
    return url


def main() -> int:
    counts: collections.Counter[str] = collections.Counter()
    for sj in sorted((ROOT / "skills").glob("*/source.json")):
        d = json.loads(sj.read_text(encoding="utf-8"))
        if d["review"]["status"] == "approved":
            counts[source_key(d)] += 1
    total = sum(counts.values())
    breaches = []
    print(f"approved skills: {total}; cap {CAP:.0%}")
    for src, n in counts.most_common(12):
        share = n / total if total else 0
        flag = ""
        if share > CAP:
            if src not in GRANDFATHERED:
                breaches.append(f"{src}: {n} ({share:.1%}) is new above the cap")
            elif n > GRANDFATHERED[src]:
                breaches.append(f"{src}: grew from {GRANDFATHERED[src]} to {n}")
            else:
                flag = " (grandfathered)"
        print(f"  {n:5d} {share:5.1%} {src}{flag}")
    if "--check" in sys.argv[1:]:
        for b in breaches:
            print("BREACH:", b)
        return 1 if breaches else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
