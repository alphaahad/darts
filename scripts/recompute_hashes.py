#!/usr/bin/env python3
"""Recompute content_sha256 for every skills/*/source.json.

The value is the hash reported by scripts/scan_skill.py: every file in the
skill folder except the root source.json (which stores the value) and generated
Python bytecode (__pycache__/, *.pyc, *.pyo), in sorted relative-path order,
each fed in as path + NUL + bytes + NUL.

    python scripts/recompute_hashes.py           # rewrite stale hashes in place
    python scripts/recompute_hashes.py --check   # exit 1 and list stale ids

Only the hash value on the "content_sha256" line is replaced; every other byte
of source.json (formatting, line endings) is left exactly as it was.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
sys.path.insert(0, str(Path(__file__).resolve().parent))

import scan_skill  # noqa: E402  (sibling module; scripts/ must be on sys.path)

HASH_VALUE = re.compile(r'("content_sha256"\s*:\s*")([0-9a-f]{64})(")')


def actual_hash(skill_dir: Path) -> str:
    return scan_skill.scan(skill_dir)["content_sha256"]


def main() -> int:
    check = "--check" in sys.argv[1:]
    records = sorted(SKILLS.glob("*/source.json"))
    stale = []
    for record in records:
        text = record.read_bytes().decode("utf-8")
        stored = json.loads(text)["content_sha256"]
        actual = actual_hash(record.parent)
        if stored == actual:
            continue
        stale.append(record.parent.name)
        if check:
            continue
        new_text, count = HASH_VALUE.subn(lambda m: m.group(1) + actual + m.group(3), text, count=1)
        if count != 1:
            print(f"{record}: no single content_sha256 value to replace", file=sys.stderr)
            return 2
        record.write_bytes(new_text.encode("utf-8"))

    if check:
        if stale:
            print(f"{len(stale)} stale content_sha256 record(s):")
            for skill_id in stale:
                print(f"  {skill_id}")
            return 1
        print(f"all {len(records)} content hashes match")
        return 0
    print(f"{len(stale)} of {len(records)} content hashes rewritten")
    return 0


if __name__ == "__main__":
    sys.exit(main())
