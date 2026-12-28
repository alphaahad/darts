#!/usr/bin/env python3
"""Machine-assisted R23 re-audit for regulated-market skills (Phase 2.5).

For every approved skill whose primary or additional category starts with
health, legal or finance, checks the skill text for boundary wording: that it
is general information or drafting help, not professional advice, and that a
qualified professional should be consulted. Skills without any such wording
are listed for a human read. This is a triage aid, not a replacement for the
human R23 review.

    python scripts/audit_r23.py
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOUNDARY = re.compile(
    r"not\s+(?:a\s+|an\s+)?(?:substitute\s+for\s+)?(?:legal|medical|health|financial|tax|investment|professional|accounting|clinical|therapy)[^.\n]{0,40}advice"
    r"|not\s+(?:legal|medical|financial|tax|investment|accounting)\s+advice"
    r"|does\s+not\s+(?:constitute|provide)\s+(?:legal|medical|financial|tax|professional)"
    r"|qualified\s+(?:professional|attorney|lawyer|doctor|physician|clinician|accountant|financial|advisor|therapist|counsel)"
    r"|consult\s+(?:a\s+|an\s+|your\s+)?(?:qualified|licensed|professional|attorney|lawyer|doctor|physician|clinician|accountant|financial|advisor|therapist|cpa|tax)"
    r"|professional\s+(?:advice|help|guidance|judgment)\s+is\s+recommended"
    r"|seek\s+(?:professional|medical|legal|financial)"
    r"|不构成(?:投资|法律|医疗|财务|税务|专业)建议"
    r"|非投资建议|持牌投资顾问|具备资质的[^\n。]{0,12}顾问",
    re.I,
)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--write", action="store_true", help="write reviews/R23-AUDIT-2026-12-21.md")
    args = ap.parse_args(argv)
    regulated = []
    missing = []
    for sj in sorted((ROOT / "skills").glob("*/source.json")):
        d = json.loads(sj.read_text(encoding="utf-8"))
        if d["review"]["status"] != "approved":
            continue
        cats = d["categories"]
        allc = [cats["primary"]] + list(cats.get("also", []))
        markets = {c.split("/")[0] for c in allc}
        if not markets & {"health", "legal", "finance"}:
            continue
        sid = d["id"]
        text = ""
        for f in sj.parent.rglob("*"):
            if f.is_file() and f.suffix.lower() in (".md", ".txt"):
                text += f.read_text(encoding="utf-8", errors="replace") + "\n"
        has = bool(BOUNDARY.search(text))
        regulated.append((sid, cats["primary"], has))
        if not has:
            missing.append((sid, cats["primary"], d["description"][:120].replace("\n", " ")))
    if args.write:
        lines = ["# R23 re-audit (machine-assisted), 2026-12-21", "",
                 f"Approved skills in health, legal or finance: {len(regulated)}.",
                 f"Boundary wording found: {len(regulated) - len(missing)}.",
                 f"Needs a human R23 read (no boundary wording found): {len(missing)}.", "",
                 "A human read must confirm: general information/drafting aid only, no professional-advice presentation,",
                 "and a pointer to a qualified professional where the task could touch a decision.", "",
                 "## Needs human read", "", "| Id | Role | Description |", "|---|---|---|"]
        for sid, role, desc in missing:
            lines.append(f"| `{sid}` | `{role}` | {desc} |")
        out = ROOT / "reviews" / "R23-AUDIT-2026-12-21.md"
        out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"regulated {len(regulated)}, with wording {len(regulated) - len(missing)}, needs read {len(missing)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
