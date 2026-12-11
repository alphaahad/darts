"""Generate TAXONOMY.md from taxonomy/taxonomy.json, and check it is well formed.

Usage: python scripts/build_taxonomy.py        (writes TAXONOMY.md)
       python scripts/build_taxonomy.py --check (fails if TAXONOMY.md is out of date)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "taxonomy" / "taxonomy.json"
OUT = ROOT / "TAXONOMY.md"
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def validate(tax):
    seen = set()
    for m in tax["markets"]:
        assert SLUG.match(m["id"]), f"bad market id {m['id']}"
        assert m["id"] not in seen, f"duplicate market {m['id']}"
        seen.add(m["id"])
        role_ids = set()
        for r in m["roles"]:
            assert SLUG.match(r["id"]), f"bad role id {m['id']}/{r['id']}"
            assert r["id"] not in role_ids, f"duplicate role {m['id']}/{r['id']}"
            role_ids.add(r["id"])


def render(tax):
    markets = tax["markets"]
    n_roles = sum(len(m["roles"]) for m in markets)
    lines = [
        "# Taxonomy: markets, roles and audiences",
        "",
        f"**Version {tax['version']} · {tax['updated']}** · {len(markets)} markets · {n_roles} roles",
        "",
        "> Generated from [`taxonomy/taxonomy.json`](taxonomy/taxonomy.json) by `scripts/build_taxonomy.py`. Edit the JSON, not this file.",
        "",
        "Skilling is for everyone: every job, every field, and everyday life. Every skill is filed under",
        "**one primary role** (written `market/role`, for example `product/pm`) and may list more.",
        "Facets then say who it is for, how much they need to know, and what it does.",
        "",
        "Markets marked **regulated** (finance, legal, health) carry an extra rule: skills there must say they",
        "inform or assist, and must not present themselves as professional advice ([SAFETY.md R23](SAFETY.md#6-automatic-rejection)).",
        "",
        "## Markets",
        "",
        "| Market | Roles | For |",
        "|---|---|---|",
    ]
    for m in markets:
        tag = " · **regulated**" if m.get("regulated") else ""
        lines.append(f"| [{m['name']}](#{m['id']}) | {len(m['roles'])} | {m['description']}{tag} |")
    lines.append("")
    for m in markets:
        lines += [f"<a id=\"{m['id']}\"></a>", f"## {m['name']}", "", m["description"], ""]
        lines += ["| Role | Id | Example skills |", "|---|---|---|"]
        for r in m["roles"]:
            lines.append(f"| {r['name']} | `{m['id']}/{r['id']}` | {', '.join(r['examples'])} |")
        lines.append("")
    lines += ["## Facets", ""]
    for key, facet in tax["facets"].items():
        lines += [f"### `{key}`", "", facet["description"], "", "| Value | Meaning |", "|---|---|"]
        for v, meaning in facet["values"].items():
            lines.append(f"| `{v}` | {meaning} |")
        lines.append("")
    lines += [
        "## Adding to the taxonomy",
        "",
        "Missing a field or role? Open a pull request editing `taxonomy/taxonomy.json`, then run",
        "`python scripts/build_taxonomy.py`. Ids are lowercase and hyphenated, and never change once a skill uses them.",
        "",
    ]
    return "\n".join(lines)


def main():
    tax = json.loads(SRC.read_text(encoding="utf-8"))
    validate(tax)
    text = render(tax)
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            sys.exit("TAXONOMY.md is out of date: run python scripts/build_taxonomy.py")
        print("TAXONOMY.md is up to date")
        return
    OUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {OUT.name}: {len(tax['markets'])} markets, {sum(len(m['roles']) for m in tax['markets'])} roles")


if __name__ == "__main__":
    main()
