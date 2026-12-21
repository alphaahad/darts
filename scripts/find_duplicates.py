#!/usr/bin/env python3
"""Find near-duplicate skills across the catalogue (Phase 2.5).

Compares descriptions with word shingles and lists pairs with high Jaccard
overlap for a human merge-or-differentiate decision. Triage aid only.

    python scripts/find_duplicates.py
"""
from __future__ import annotations

import collections
import itertools
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOP = set("the a an and or of to for in on with your you that this it is are be as by from at when use using into not".split())
THRESHOLD = 0.6


def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP and len(w) > 1]


def main() -> int:
    recs = []
    for sj in sorted((ROOT / "skills").glob("*/source.json")):
        d = json.loads(sj.read_text(encoding="utf-8"))
        if d["review"]["status"] != "approved":
            continue
        w = words(d.get("description", ""))
        if len(w) < 4:
            continue
        sh = {" ".join(w[i:i + 3]) for i in range(len(w) - 2)}
        recs.append((d["id"], sh))
    index = collections.defaultdict(set)
    for i, (_, sh) in enumerate(recs):
        for s in sh:
            index[s].add(i)
    pairs = collections.Counter()
    for s, ids in index.items():
        if len(ids) > 200:
            continue
        for a, b in itertools.combinations(sorted(ids), 2):
            pairs[(a, b)] += 1
    found = []
    for (a, b), common in pairs.items():
        sa, sb = recs[a][1], recs[b][1]
        j = common / len(sa | sb)
        if j >= THRESHOLD:
            found.append((j, recs[a][0], recs[b][0]))
    found.sort(reverse=True)
    lines = ["# Near-duplicate skills (machine-assisted), 2026-12-21", "",
             f"Approved skills compared: {len(recs)}. Pairs with description shingle Jaccard >= {THRESHOLD}: {len(found)}.", "",
             "Each pair needs a merge-or-differentiate decision by a human.", "",
             "| Overlap | Skill A | Skill B |", "|---|---|---|"]
    for j, a, b in found[:200]:
        lines.append(f"| {j:.2f} | `{a}` | `{b}` |")
    out = ROOT / "reviews" / "DUPLICATES-2026-12-21.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("pairs", len(found))
    for j, a, b in found[:15]:
        print(f"{j:.2f}", a, "|", b)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
