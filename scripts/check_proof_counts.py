#!/usr/bin/env python3
"""Generate or verify site/src/proof-counts.json against reviews/.

Vercel excludes reviews/ via .vercelignore, so the production build falls back
to site/src/proof-counts.json. Running this script in CI guarantees the snapshot
never silently drifts from reviews/.

    python scripts/check_proof_counts.py --check   # exit 1 if out of date
    python scripts/check_proof_counts.py --write   # regenerate site/src/proof-counts.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "site" / "src" / "proof-counts.json"


def compute_counts(root: Path = ROOT) -> dict:
    reviews_dir = root / "reviews"
    rej_dir = reviews_dir / "rejected"
    reports = sorted(reviews_dir.glob("*/*sandbox-report.md")) if reviews_dir.is_dir() else []
    verdicts: dict[str, int] = {}
    for p in reports:
        text = p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"verdict=([A-Z]+)", text) or re.search(r"\*\*Verdict:\s*([A-Z]+)\*\*", text)
        v = m.group(1) if m else "UNRECORDED"
        verdicts[v] = verdicts.get(v, 0) + 1
    rejected = len(list(rej_dir.glob("*.md"))) if rej_dir.is_dir() else 0
    return {
        "reports": len(reports),
        "verdicts": {k: verdicts[k] for k in sorted(verdicts)},
        "rejected": rejected,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="exit 1 if proof-counts.json is out of date")
    mode.add_argument("--write", action="store_true", help="update site/src/proof-counts.json")
    args = ap.parse_args(argv)

    actual = compute_counts()
    if args.write:
        CACHE.write_text(json.dumps(actual, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"wrote {CACHE.relative_to(ROOT)}: {actual}")
        return 0

    if not CACHE.is_file():
        print(f"missing {CACHE.relative_to(ROOT)}; run python scripts/check_proof_counts.py --write", file=sys.stderr)
        return 1
    cached = json.loads(CACHE.read_text(encoding="utf-8"))
    if cached != actual:
        print(f"proof-counts.json is out of date: cached={cached} actual={actual}", file=sys.stderr)
        print("run: python scripts/check_proof_counts.py --write", file=sys.stderr)
        return 1
    print(f"proof-counts.json is up to date ({actual['reports']} reports, {actual['rejected']} rejected)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
