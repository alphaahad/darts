#!/usr/bin/env python3
"""darts - single-file CLI for the Darts registry (https://darts.surf).

Commands:
  darts search <query> [--market M] [--class A|B|C] [--licence L] [--limit N] [--json]
  darts install <id> [--dir DIR] [--force]
  darts verify <id|folder>

Single file, Python 3 standard library only. It talks to the public read-only
API (/api/v1), downloads a skill's reviewed zip, and verifies its RSA signature
against the published public key before installing.
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import hmac
import json
import os
import pathlib
import shutil
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
import zipfile

SITE = os.environ.get("DARTS_SITE", "https://darts.surf").rstrip("/")
UA = "darts-cli/1.0"
ASSET_EXT = {".gif", ".ico", ".jpeg", ".jpg", ".otf", ".png", ".ttf", ".webp", ".woff", ".woff2"}
BINARY_MAGIC = (b"MZ", b"\x7fELF", b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"PK\x03\x04", b"\x1f\x8b", b"Rar!", b"7z\xbc\xaf")
CREDITS_MARKER = b"Listed by Darts, a free, non-commercial collection:"
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"


def die(message: str, code: int = 1) -> "NoReturn":
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(code)


def _get(url: str, timeout: int = 30) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            die(f"not found: {url}")
        die(f"HTTP {exc.code} from {url}")
    except urllib.error.URLError as exc:
        die(f"could not reach {url}: {exc.reason}")


def _get_json(url: str) -> dict:
    try:
        return json.loads(_get(url).decode("utf-8"))
    except ValueError:
        die(f"invalid JSON from {url}")


def _b64u_decode(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


SHA256_DIGEST_INFO = bytes.fromhex("3031300d060960864801650304020105000420")


def signing_message(skill_id: str, content_sha256: str, risk_class: str) -> bytes:
    return f"darts-skill-v1\n{skill_id}\n{risk_class}\n{content_sha256}\n".encode("utf-8")


def verify_signature(message: bytes, signature: str, pub: dict) -> bool:
    try:
        n = int.from_bytes(_b64u_decode(pub["n"]), "big")
        e = int(pub["e"])
        k = (int(pub["modulus_bits"]) + 7) // 8
        sig = int.from_bytes(_b64u_decode(signature), "big")
        if sig >= n:
            return False
        em = pow(sig, e, n).to_bytes(k, "big")
        digest = hashlib.sha256(message).digest()
        t = SHA256_DIGEST_INFO + digest
        expected = b"\x00\x01" + b"\xff" * (k - len(t) - 3) + b"\x00" + t
        return hmac.compare_digest(em, expected)
    except Exception:
        return False


def skill_folder_hash(folder: pathlib.Path) -> str:
    digest = hashlib.sha256()
    files = sorted((p for p in folder.rglob("*") if p.is_file() and not p.is_symlink()),
                   key=lambda p: p.relative_to(folder).as_posix())
    for p in files:
        rel = p.relative_to(folder).as_posix()
        parts = rel.split("/")
        if rel == "source.json" or "__pycache__" in parts or rel.endswith((".pyc", ".pyo")):
            continue
        data = p.read_bytes()
        if rel == "CREDITS.txt" and CREDITS_MARKER in data:
            continue
        is_asset = p.suffix.lower() in ASSET_EXT
        if not is_asset and not any(data.startswith(m) for m in BINARY_MAGIC):
            data = data.replace(b"\r\n", b"\n")
        digest.update(rel.encode() + b"\0" + data + b"\0")
    return digest.hexdigest()


def _verify_registry_entry(skill_id: str, meta: dict) -> None:
    pub = _get_json(f"{SITE}/keys/darts-public-key.json")
    sig = _get_json(f"{SITE}/signatures/{skill_id}.json")
    if sig.get("key_id") != pub.get("key_id"):
        die(f"key mismatch for {skill_id}: signature key {sig.get('key_id')} != public key {pub.get('key_id')}")
    if sig.get("content_sha256") != meta.get("content_sha256") or sig.get("risk_class") != meta.get("risk_class"):
        die(f"signed record for {skill_id} does not match the API metadata")
    msg = signing_message(skill_id, meta["content_sha256"], meta["risk_class"])
    if not verify_signature(msg, sig.get("signature", ""), pub):
        die(f"signature verification failed for {skill_id}")
    print(f"signature OK: {skill_id} (key {pub['key_id']}, sha256 {meta['content_sha256'][:12]}...)")


def _color(text: str, code: str) -> str:
    if sys.stdout.isatty():
        return f"{code}{text}{RESET}"
    return text


def cmd_search(args: argparse.Namespace) -> int:
    params = {"limit": str(max(1, min(100, args.limit)))}
    if args.query:
        params["q"] = args.query
    if args.market:
        params["market"] = args.market
    if args.risk_class:
        params["risk_class"] = args.risk_class.upper()
    if args.licence:
        params["licence"] = args.licence
    data = _get_json(f"{SITE}/api/v1/skills?{urllib.parse.urlencode(params)}")
    if args.json:
        print(json.dumps(data, indent=2, ensure_ascii=False))
        return 0
    skills = data.get("skills") or []
    if not skills:
        print("No approved darts matched.")
        return 0
    print(_color(f"{data.get('total', len(skills))} match(es); showing {len(skills)}", DIM))
    for s in skills:
        credit = s.get("credit") or {}
        print(f"{_color(s['id'], BOLD)}  [{s.get('risk_class', 'A')}]  {s.get('name', '')}")
        print(f"  {s.get('description', '')[:160]}")
        print(f"  {_color('credit:', DIM)} {credit.get('author') or 'unknown'} / {credit.get('licence') or 'see source'} / {credit.get('source_url') or 'n/a'}")
    return 0


def _safe_extract(zf: zipfile.ZipFile, dest: pathlib.Path, skill_id: str) -> None:
    root = dest.resolve()
    for info in zf.infolist():
        name = info.filename.replace("\\", "/")
        if not name.startswith(f"{skill_id}/"):
            die(f"unexpected file in zip: {name}")
        target = (dest / name).resolve()
        if root not in target.parents and target != root:
            die(f"unsafe path in zip: {name}")
        if info.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with zf.open(info) as src, open(target, "wb") as out:
            shutil.copyfileobj(src, out)


def cmd_install(args: argparse.Namespace) -> int:
    skill_id = args.id.strip().lower()
    meta = _get_json(f"{SITE}/api/v1/skills/{urllib.parse.quote(skill_id)}")
    print(f"Reviewing {_color(skill_id, BOLD)}: risk class {meta.get('risk_class')}, licence {meta.get('licence') or 'see source'}")
    print(f"Author: {meta.get('author') or 'unknown'} | Source: {meta.get('source_url') or 'n/a'}")
    _verify_registry_entry(skill_id, meta)

    dest_parent = pathlib.Path(args.dir or ".").resolve()
    dest = dest_parent / skill_id
    if dest.exists() and not args.force:
        die(f"{dest} already exists (use --force to replace it)")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="darts-"))
    try:
        zip_path = tmp / f"dart-{skill_id}.zip"
        zip_path.write_bytes(_get(f"{SITE}/downloads/dart-{skill_id}.zip", timeout=60))
        with zipfile.ZipFile(zip_path) as zf:
            _safe_extract(zf, tmp / "out", skill_id)
        extracted = tmp / "out" / skill_id
        actual = skill_folder_hash(extracted)
        if actual != meta.get("content_sha256"):
            die(f"content hash mismatch for {skill_id}: got {actual[:12]}..., expected {meta.get('content_sha256', '')[:12]}...")
        if dest.exists():
            shutil.rmtree(dest)
        dest_parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(extracted, dest)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"Verified and installed to {dest}")
    print(f"Credit: {meta.get('author') or 'unknown'} / {meta.get('licence') or 'see source'} / {meta.get('source_url') or 'n/a'}")
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    target = args.target
    folder = pathlib.Path(target).expanduser()
    if folder.is_dir():
        skill_id = folder.name
        meta = _get_json(f"{SITE}/api/v1/skills/{urllib.parse.quote(skill_id)}")
        _verify_registry_entry(skill_id, meta)
        actual = skill_folder_hash(folder)
        if actual != meta.get("content_sha256"):
            die(f"content hash mismatch for {folder}: local {actual[:12]}... != registry {meta.get('content_sha256', '')[:12]}...")
        print(f"hash OK: {skill_id} matches the signed registry")
        return 0
    skill_id = target.strip().lower()
    meta = _get_json(f"{SITE}/api/v1/skills/{urllib.parse.quote(skill_id)}")
    _verify_registry_entry(skill_id, meta)
    print("registry record verified (run 'darts verify <folder>' to check local files)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="darts", description="Search, install and verify Darts skills.")
    sub = p.add_subparsers(dest="command", required=True)
    ps = sub.add_parser("search", help="Search approved skills")
    ps.add_argument("query", nargs="?", default="")
    ps.add_argument("--market")
    ps.add_argument("--class", dest="risk_class", choices=["A", "B", "C", "a", "b", "c"])
    ps.add_argument("--licence")
    ps.add_argument("--limit", type=int, default=10)
    ps.add_argument("--json", action="store_true")
    ps.set_defaults(func=cmd_search)
    pi = sub.add_parser("install", help="Verify and install a skill by id")
    pi.add_argument("id")
    pi.add_argument("--dir", help="Parent folder to install into (default: current folder)")
    pi.add_argument("--force", action="store_true")
    pi.set_defaults(func=cmd_install)
    pv = sub.add_parser("verify", help="Verify a skill id or local folder")
    pv.add_argument("target")
    pv.set_defaults(func=cmd_verify)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
