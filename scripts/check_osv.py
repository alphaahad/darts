#!/usr/bin/env python3
"""Query OSV (https://api.osv.dev) for known CVEs in pinned skill dependencies.

Usage:
    python scripts/check_osv.py                  # check all approved skills/*/source.json
    python scripts/check_osv.py --all            # check all skills/*/source.json
    python scripts/check_osv.py skills/<id>      # check one skill folder (source.json + requirements.txt + package.json)
    python scripts/check_osv.py --json           # emit JSON report
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OSV_BATCH = "https://api.osv.dev/v1/querybatch"
OSV_VULN = "https://api.osv.dev/v1/vulns/{id}"


def parse_spec(spec: str) -> tuple[str, str, str] | None:
    """Parse 'pkg==ver' (PyPI) or 'pkg@ver' / '@scope/pkg@ver' (npm)."""
    spec = spec.strip()
    if not spec or spec.startswith("#"):
        return None
    if "==" in spec:
        name, ver = spec.split("==", 1)
        name = name.split("[", 1)[0].strip()
        ver = ver.split(";", 1)[0].strip()
        if name and ver and re.match(r"^[0-9]", ver):
            return ("PyPI", name, ver)
    elif "@" in spec:
        idx = spec.rfind("@")
        if idx > 0:
            name, ver = spec[:idx].strip(), spec[idx + 1 :].strip()
            if name and ver and re.match(r"^[0-9]", ver):
                return ("npm", name, ver)
    return None


def collect_from_skill(folder: Path) -> list[dict]:
    items: list[dict] = []
    seen: set[tuple[str, str, str]] = set()

    def add(eco: str, name: str, ver: str, src: str):
        key = (eco, name.lower(), ver)
        if key not in seen:
            seen.add(key)
            items.append({"ecosystem": eco, "name": name, "version": ver, "source": src, "skill": folder.name})

    sj = folder / "source.json"
    if sj.is_file():
        data = json.loads(sj.read_text(encoding="utf-8"))
        for pkg in (data.get("capabilities") or {}).get("installs_packages") or []:
            parsed = parse_spec(pkg)
            if parsed:
                add(*parsed, "source.json")

    for req in folder.rglob("requirements*.txt"):
        for line in req.read_text(encoding="utf-8", errors="replace").splitlines():
            parsed = parse_spec(line)
            if parsed:
                add(*parsed, req.relative_to(folder).as_posix())

    for pj in folder.rglob("package.json"):
        try:
            pdata = json.loads(pj.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for section in ("dependencies", "devDependencies"):
            for name, ver in (pdata.get(section) or {}).items():
                if isinstance(ver, str) and re.match(r"^[0-9]", ver):
                    add("npm", name, ver, pj.relative_to(folder).as_posix())
    return items


def query_osv(packages: list[dict]) -> list[dict]:
    if not packages:
        return []
    queries = [
        {"package": {"ecosystem": p["ecosystem"], "name": p["name"]}, "version": p["version"]}
        for p in packages
    ]
    req = urllib.request.Request(
        OSV_BATCH,
        data=json.dumps({"queries": queries}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        batch = json.loads(resp.read().decode("utf-8"))

    findings = []
    vuln_cache: dict[str, dict] = {}
    for pkg, res in zip(packages, batch.get("results") or []):
        vulns = res.get("vulns") or []
        if not vulns:
            continue
        details = []
        for v in vulns:
            vid = v["id"]
            if vid not in vuln_cache:
                try:
                    with urllib.request.urlopen(OSV_VULN.format(id=vid), timeout=15) as vr:
                        vuln_cache[vid] = json.loads(vr.read().decode("utf-8"))
                except (OSError, urllib.error.URLError, json.JSONDecodeError):
                    vuln_cache[vid] = v
            full = vuln_cache[vid]
            sev = (full.get("database_specific") or {}).get("severity") or "UNKNOWN"
            details.append({"id": vid, "severity": sev, "summary": (full.get("summary") or "")[:120]})
        findings.append({**pkg, "vulns": details})
    return findings


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target", nargs="?", help="Optional skill folder path")
    ap.add_argument("--all", action="store_true", help="Include unapproved skills under skills/")
    ap.add_argument("--json", action="store_true", help="Output JSON")
    args = ap.parse_args(argv)

    packages: list[dict] = []
    if args.target:
        folder = Path(args.target).resolve()
        if not folder.is_dir():
            sys.exit(f"not a folder: {folder}")
        packages = collect_from_skill(folder)
    else:
        for sj in sorted((ROOT / "skills").glob("*/source.json")):
            data = json.loads(sj.read_text(encoding="utf-8"))
            if not args.all and (data.get("review") or {}).get("status") != "approved":
                continue
            packages.extend(collect_from_skill(sj.parent))

    try:
        findings = query_osv(packages)
    except (OSError, urllib.error.URLError) as e:
        print(f"OSV query failed: {e}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps({"checked": len(packages), "findings": findings}, indent=2))
    else:
        print(f"Checked {len(packages)} pinned package(s); {len(findings)} with OSV advisories.")
        for f in findings:
            vlist = ", ".join(f"{v['id']} ({v['severity']})" for v in f["vulns"])
            print(f"  [OSV] {f['skill']} ({f['ecosystem']} {f['name']}=={f['version']}): {vlist}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
