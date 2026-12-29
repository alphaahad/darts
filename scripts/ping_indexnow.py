#!/usr/bin/env python3
"""Submit updated darts.surf URLs to IndexNow (Bing, ChatGPT Search, DuckDuckGo).

Free, stdlib-only instant indexing helper. Run after a release deploy:

    python scripts/ping_indexnow.py                    # pings core landing pages
    python scripts/ping_indexnow.py --urls / /kits/    # pings specific paths
    python scripts/ping_indexnow.py --dry-run          # prints payload without sending
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY_FILE = ROOT / "site" / "src" / "assets" / "indexnow-key.txt"
HOST = "darts.surf"
SITE_URL = f"https://{HOST}"
ENDPOINT = "https://api.indexnow.org/indexnow"

DEFAULT_PATHS = [
    "/",
    "/markets/",
    "/kits/",
    "/clients/",
    "/clients/antigravity/",
    "/clients/claude-code/",
    "/clients/cursor/",
    "/developers/",
    "/safety/",
    "/proof/",
    "/stats/",
    "/about/",
    "/llms.txt",
]


def load_key() -> str:
    return KEY_FILE.read_text(encoding="utf-8").strip()


def build_payload(paths: list[str], key: str) -> dict:
    urls = []
    for p in paths:
        if p.startswith(("http://", "https://")):
            urls.append(p)
        else:
            urls.append(f"{SITE_URL}/{p.lstrip('/')}")
    return {
        "host": HOST,
        "key": key,
        "keyLocation": f"{SITE_URL}/{key}.txt",
        "urlList": urls,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--urls", nargs="*", help="Paths or full URLs to submit (defaults to core landing pages)")
    ap.add_argument("--dry-run", action="store_true", help="Print payload without sending HTTP request")
    args = ap.parse_args(argv)

    key = load_key()
    payload = build_payload(args.urls or DEFAULT_PATHS, key)
    raw = json.dumps(payload, indent=2).encode("utf-8")

    if args.dry_run:
        print(raw.decode("utf-8"))
        return 0

    req = urllib.request.Request(
        ENDPOINT,
        data=raw,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            print(f"IndexNow accepted {len(payload['urlList'])} URL(s): HTTP {r.status}")
            return 0
    except urllib.error.HTTPError as e:
        print(f"IndexNow error: HTTP {e.code} {e.read().decode('utf-8', errors='replace')[:200]}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"IndexNow request failed: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
