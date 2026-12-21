#!/usr/bin/env python3
"""Machine-assisted usefulness score (Phase 2.5).

Rubric (0-3, one point each):
  1. Clarity of trigger: the description names when to use the skill (40-600
     characters, says "use when"/"use for" or opens with an action verb).
  2. Non-overlap: no near-duplicate description shingle overlap >= 0.6 with
     another approved skill.
  3. Real-world testability: SKILL.md has a concrete procedure (numbered steps
     or two or more section headings) and an example or output description.

The score is a triage aid; the human spot-check confirms it.

    python scripts/score_usefulness.py
"""
from __future__ import annotations

import collections
import itertools
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STOP = set("the a an and or of to for in on with your you that this it is are be as by from at when use using into not".split())


def words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP and len(w) > 1]


def dup_ids(recs: list[tuple[str, str]]) -> set[str]:
    shingles = []
    for sid, desc in recs:
        w = words(desc)
        shingles.append({" ".join(w[i:i + 3]) for i in range(max(0, len(w) - 2))})
    index = collections.defaultdict(set)
    for i, sh in enumerate(shingles):
        for s in sh:
            index[s].add(i)
    pairs = collections.Counter()
    for s, ids in index.items():
        if len(ids) > 200:
            continue
        for a, b in itertools.combinations(sorted(ids), 2):
            pairs[(a, b)] += 1
    dups = set()
    for (a, b), common in pairs.items():
        u = len(shingles[a] | shingles[b])
        if u and common / u >= 0.6:
            dups.add(recs[a][0])
            dups.add(recs[b][0])
    return dups


def main() -> int:
    recs = []
    for sj in sorted((ROOT / "skills").glob("*/source.json")):
        d = json.loads(sj.read_text(encoding="utf-8"))
        if d["review"]["status"] == "approved":
            recs.append((d["id"], d.get("description", ""), d["categories"]["primary"], sj.parent))
    dups = dup_ids([(s, d) for s, d, _, _ in recs])
    scores = []
    for sid, desc, role, folder in recs:
        trig = 1 if 40 <= len(desc) <= 600 and (re.search(r"\buse (when|for|this|to)\b", desc, re.I) or re.match(r"[A-Z][a-z]+", desc)) else 0
        distinct = 0 if sid in dups else 1
        md = ""
        for f in folder.rglob("*.md"):
            if f.name.upper() == "SKILL.MD":
                md = f.read_text(encoding="utf-8", errors="replace")
                break
        steps = len(re.findall(r"^\s*(?:\d+\.|[-*])\s+", md, re.M))
        heads = len(re.findall(r"^#{2,3}\s+", md, re.M))
        testable = 1 if (steps >= 3 or heads >= 2) and re.search(r"(?i)example|output|template|format", md) else 0
        scores.append((sid, trig + distinct + testable, trig, distinct, testable, role))
    avg = sum(s[1] for s in scores) / len(scores) if scores else 0
    low = [s for s in scores if s[1] <= 1]
    lines = ["# Usefulness scores (machine-assisted), 2026-12-21", "",
             "Rubric: trigger clarity (1) + non-overlap (1) + testability (1); maximum 3.", "",
             f"Approved skills scored: {len(scores)}; average {avg:.2f}.",
             f"Score 3: {sum(1 for s in scores if s[1] == 3)}; score 2: {sum(1 for s in scores if s[1] == 2)}; "
             f"score 1: {sum(1 for s in scores if s[1] == 1)}; score 0: {sum(1 for s in scores if s[1] == 0)}.", "",
             f"Near-duplicate skills (overlap scored 0): {len(dups)}.", "",
             "## Needs a human spot-check (score 0-1)", "", "| Id | Score | Trigger | Distinct | Testable | Role |", "|---|---|---|---|---|---|"]
    for sid, sc, t, d_, te, role in low[:300]:
        lines.append(f"| `{sid}` | {sc} | {t} | {d_} | {te} | `{role}` |")
    out = ROOT / "reviews" / "USEFULNESS-2026-12-21.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"scored {len(scores)} avg {avg:.2f} low {len(low)} dups {len(dups)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
