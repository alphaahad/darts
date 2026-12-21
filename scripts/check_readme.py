#!/usr/bin/env python3
"""Keep README.md true (CI-enforced rule).

    python scripts/check_readme.py          # check: facts block, links, layout paths
    python scripts/check_readme.py --write  # regenerate the facts block in place

The block between <!-- darts-facts:start --> and <!-- darts-facts:end --> is
generated from the skill records and the taxonomy, so the headline numbers can
never go stale: whenever an approval, a re-grade or a queued report changes
them, CI fails until the block is regenerated and committed with the change.

The check also fails on:
  - a local Markdown link in README.md that points at a missing file;
  - a path listed in the repository-layout fence that no longer exists.
"""
from __future__ import annotations

import glob
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
START = "<!-- darts-facts:start -->"
END = "<!-- darts-facts:end -->"


def registry_state() -> dict:
    counts = {"approved": 0, "awaiting": 0}
    classes = {"approved": {"A": 0, "B": 0, "C": 0}, "awaiting": {"A": 0, "B": 0, "C": 0}}
    queue = {"total": 0, "sandbox": 0, "second": 0}
    for path in glob.glob(str(ROOT / "skills" / "*" / "source.json")):
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        rv = d.get("review") or {}
        risk = d.get("risk_class") or "A"
        group = "approved" if rv.get("status") == "approved" else "awaiting"
        counts[group] += 1
        classes[group][risk] = classes[group].get(risk, 0) + 1
        if group == "awaiting" and risk in ("B", "C"):
            queue["total"] += 1
            if (ROOT / "reviews" / d["id"] / "2026-12-21-sandbox-report.md").is_file():
                queue["sandbox"] += 1
            if (ROOT / "reviews" / d["id"] / "2026-12-21-second-review.md").is_file():
                queue["second"] += 1
    counts["classes"] = classes
    counts["queue"] = queue
    return counts


def taxonomy_state() -> tuple[int, int]:
    data = json.loads((ROOT / "taxonomy" / "taxonomy.json").read_text(encoding="utf-8"))
    markets = data["markets"] if isinstance(data, dict) else data
    return len(markets), sum(len(m.get("roles") or []) for m in markets)


def facts_block() -> str:
    st = registry_state()
    c = st["classes"]
    q = st["queue"]
    markets, roles = taxonomy_state()
    return "\n".join([
        START,
        f"> **Status: {st['approved']:,} skills approved, {st['awaiting']:,} awaiting sign-off.**",
        f"> Approved: {c['approved']['A']:,} Class A (instructions only), {c['approved']['B']:,} Class B (local code), "
        f"{c['approved']['C']:,} Class C (goes online).",
        f"> Awaiting: {c['awaiting']['A']:,} A, {c['awaiting']['B']:,} B, {c['awaiting']['C']:,} C. "
        f"Across {markets} markets and {roles} roles.",
        f"> Class B/C queue: {q['total']} skills, {q['sandbox']} sandbox reports, {q['second']} independent second reviews.",
        f"> See [FLOW.md](FLOW.md) for the whole journey and [DECISIONS.md](DECISIONS.md) for the dated log.",
        END,
    ])


def layout_problems(text: str) -> list[str]:
    problems = []
    in_fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence or not line or line.startswith(" "):
            continue
        token = line.split()[0]
        for part in token.split(","):
            part = part.rstrip(",").strip()
            if not part:
                continue
            if "<" in part:
                part = part.split("<")[0]
            part = part.rstrip("/")
            if not part or "…" in part:
                continue
            if not (ROOT / part).exists():
                problems.append(f"layout path missing: {part}")
    return problems


def link_problems(text: str) -> list[str]:
    problems = []
    for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)\)", text):
        url = m.group(1)
        if url.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = url.split("#")[0].split("?")[0]
        if not target:
            continue
        if not (ROOT / target.lstrip("/")).exists():
            problems.append(f"broken link: {url}")
    return problems


def main() -> int:
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print(f"README.md is missing the facts block markers {START} / {END}", file=sys.stderr)
        return 1
    updated = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: facts_block(), text, flags=re.S)
    if "--write" in sys.argv[1:]:
        README.write_text(updated, encoding="utf-8", newline="\n")
        print("README.md facts block updated")
        return 0
    problems = []
    if updated != text:
        problems.append("facts block is stale; run: python scripts/check_readme.py --write")
    problems += link_problems(updated)
    problems += layout_problems(updated)
    if problems:
        for p in problems:
            print(p, file=sys.stderr)
        return 1
    print("README.md is up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
