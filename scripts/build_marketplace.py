#!/usr/bin/env python3
"""Generate .claude-plugin/marketplace.json from approved skills in skills/.

Only skills with review.status == "approved" are included. Skills are grouped
into one plugin bundle per taxonomy market (strict: false) so users can install
by field or browse the full Darts marketplace in Claude Code:

    /plugin marketplace add alphaahad/darts
    /plugin install darts-everyday@darts

Use --check to verify the committed manifest is up to date (exit 1 if not);
CI runs that so a stale marketplace.json cannot be merged.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".claude-plugin" / "marketplace.json"


def build(tax: dict) -> tuple[dict, int]:
    """Return the marketplace manifest for the given taxonomy, and its skill count."""
    by_market: dict[str, list[dict]] = {m["id"]: [] for m in tax["markets"]}

    for sj in sorted((ROOT / "skills").glob("*/source.json")):
        data = json.loads(sj.read_text(encoding="utf-8"))
        if (data.get("review") or {}).get("status") != "approved":
            continue
        sid = data["id"]
        if sid != sj.parent.name or not (sj.parent / "SKILL.md").is_file():
            continue
        market_id = data["categories"]["primary"].split("/", 1)[0]
        if market_id in by_market:
            by_market[market_id].append(data)

    plugins = []
    total_skills = 0
    for m in tax["markets"]:
        skills = sorted(by_market[m["id"]], key=lambda s: s["id"])
        if not skills:
            continue
        total_skills += len(skills)
        plugins.append({
            "name": f"darts-{m['id']}",
            "description": f"{m['name']}: {m['description']} ({len(skills)} safety-reviewed skills).",
            "version": "1.0.0",
            "author": {
                "name": "Ahad Nadeem and Darts contributors",
                "url": "https://github.com/alphaahad/darts",
            },
            "source": "./",
            "strict": False,
            "skills": [f"./skills/{s['id']}" for s in skills],
            "category": m["id"],
            "homepage": "https://github.com/alphaahad/darts",
        })

    manifest = {
        "$schema": "https://json.schemastore.org/claude-code-marketplace.json",
        "name": "darts",
        "version": "1.0.0",
        "description": (
            f"Darts: {total_skills} safety-reviewed, credited AI agent skills "
            f"across {len(plugins)} fields (SAFETY.md v1.2, CREDITS.md v1.0)."
        ),
        "owner": {
            "name": "Ahad Nadeem",
            "url": "https://github.com/alphaahad",
        },
        "plugins": plugins,
    }
    return manifest, total_skills


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate or check .claude-plugin/marketplace.json")
    parser.add_argument("--check", action="store_true", help="exit 1 if the committed manifest is out of date")
    args = parser.parse_args()

    tax = json.loads((ROOT / "taxonomy" / "taxonomy.json").read_text(encoding="utf-8"))
    manifest, total_skills = build(tax)
    text = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"

    if args.check:
        current = OUT.read_text(encoding="utf-8") if OUT.is_file() else ""
        if current != text:
            sys.exit(f"{OUT.relative_to(ROOT)} is out of date; run python scripts/build_marketplace.py")
        print(f"{OUT.relative_to(ROOT)} is up to date ({total_skills} approved skills)")
        return

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(manifest['plugins'])} market bundles, {total_skills} approved skills")


if __name__ == "__main__":
    main()
