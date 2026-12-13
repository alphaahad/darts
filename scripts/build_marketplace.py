#!/usr/bin/env python3
"""Generate .claude-plugin/marketplace.json from approved skills in skills/.

Only skills with review.status == "approved" are included. Skills are grouped
into one plugin bundle per taxonomy market (strict: false) so users can install
by field or browse the full Skilling marketplace in Claude Code:

    /plugin marketplace add alphaahad/skilling
    /plugin install skilling-everyday@skilling
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".claude-plugin" / "marketplace.json"


def main() -> None:
    tax = json.loads((ROOT / "taxonomy" / "taxonomy.json").read_text(encoding="utf-8"))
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
            "name": f"skilling-{m['id']}",
            "description": f"{m['name']}: {m['description']} ({len(skills)} safety-reviewed skills).",
            "version": "1.0.0",
            "author": {
                "name": "Ahad Nadeem and Skilling contributors",
                "url": "https://github.com/alphaahad/skilling",
            },
            "source": "./",
            "strict": False,
            "skills": [f"./skills/{s['id']}" for s in skills],
            "category": m["id"],
            "homepage": "https://github.com/alphaahad/skilling",
        })

    manifest = {
        "$schema": "https://json.schemastore.org/claude-code-marketplace.json",
        "name": "skilling",
        "version": "1.0.0",
        "description": (
            f"Skilling: {total_skills} safety-reviewed, credited AI agent skills "
            f"across {len(plugins)} fields (SAFETY.md v1.2, CREDITS.md v1.0)."
        ),
        "owner": {
            "name": "Ahad Nadeem",
            "url": "https://github.com/alphaahad",
        },
        "plugins": plugins,
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Wrote {OUT.relative_to(ROOT)}: {len(plugins)} market bundles, {total_skills} approved skills")


if __name__ == "__main__":
    main()
