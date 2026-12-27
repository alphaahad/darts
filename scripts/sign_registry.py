#!/usr/bin/env python3
"""Signing and provenance for the Darts registry (Phase 3.2).

RSASSA-PKCS1-v1_5 with SHA-256 (2048-bit RSA), pure Python standard library
so the CLI can verify without dependencies.

  python scripts/sign_registry.py keygen            # create/refresh keypair (private key stays outside the repo)
  python scripts/sign_registry.py sign              # sign every approved skill -> signatures/registry.json
  python scripts/sign_registry.py verify <id|dir>   # verify a registry entry or a skill folder

Private key path: $DARTS_SIGNING_KEY or ~/.darts-signing/private-key.json.
The private key is never written inside this repository. The public key is
committed at keys/darts-public-key.json and served at /keys/darts-public-key.json.
"""
from __future__ import annotations

import base64
import datetime as dt
import hashlib
import json
import math
import os
import secrets
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALGORITHM = "RSASSA-PKCS1-v1_5-SHA256"
PUBLIC_KEY = ROOT / "keys" / "darts-public-key.json"
REGISTRY = ROOT / "signatures" / "registry.json"
DEFAULT_PRIVATE = Path.home() / ".darts-signing" / "private-key.json"
SHA256_DIGEST_INFO = bytes.fromhex("3031300d060960864801650304020105000420")
SMALL_PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71)


def b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")


def unb64u(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def _is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in SMALL_PRIMES:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        s += 1
        d //= 2
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if a >= n:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def _gen_prime(bits: int, e: int) -> int:
    while True:
        cand = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if math.gcd(cand - 1, e) == 1 and _is_probable_prime(cand):
            return cand


def generate_keypair(bits: int = 2048, e: int = 65537) -> dict:
    p = _gen_prime(bits // 2, e)
    q = _gen_prime(bits // 2, e)
    while p == q:
        q = _gen_prime(bits // 2, e)
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    pub = {
        "key_id": hashlib.sha256(n.to_bytes((n.bit_length() + 8) // 8, "big") + e.to_bytes(4, "big")).hexdigest()[:16],
        "algorithm": ALGORITHM,
        "created": dt.date.today().isoformat(),
        "modulus_bits": n.bit_length(),
        "e": e,
        "n": b64u(n.to_bytes((n.bit_length() + 8) // 8, "big")),
    }
    priv = dict(pub)
    priv["d"] = b64u(d.to_bytes((d.bit_length() + 8) // 8, "big"))
    return priv


def keyfile_path() -> Path:
    return Path(os.environ.get("DARTS_SIGNING_KEY") or DEFAULT_PRIVATE)


def _em(message: bytes, key_bits: int) -> bytes:
    digest = hashlib.sha256(message).digest()
    t = SHA256_DIGEST_INFO + digest
    k = (key_bits + 7) // 8
    ps_len = k - len(t) - 3
    return b"\x00\x01" + b"\xff" * ps_len + b"\x00" + t


def signing_message(skill_id: str, content_sha256: str, risk_class: str) -> bytes:
    return f"darts-skill-v1\n{skill_id}\n{risk_class}\n{content_sha256}\n".encode("utf-8")


def sign_bytes(message: bytes, priv: dict) -> str:
    n = int.from_bytes(unb64u(priv["n"]), "big")
    d = int.from_bytes(unb64u(priv["d"]), "big")
    em = _em(message, int(priv["modulus_bits"]))
    sig = pow(int.from_bytes(em, "big"), d, n)
    return b64u(sig.to_bytes((n.bit_length() + 7) // 8, "big"))


def verify_bytes(message: bytes, signature: str, pub: dict) -> bool:
    n = int.from_bytes(unb64u(pub["n"]), "big")
    e = int(pub["e"])
    try:
        sig = int.from_bytes(unb64u(signature), "big")
        if sig >= n:
            return False
        em = pow(sig, e, n).to_bytes((n.bit_length() + 7) // 8, "big")
    except Exception:
        return False
    return secrets.compare_digest(em, _em(message, int(pub["modulus_bits"])))


def keygen(force: bool = False) -> int:
    path = keyfile_path()
    if path.is_file() and not force:
        priv = json.loads(path.read_text(encoding="utf-8"))
        print(f"private key already exists at {path}; keeping it (use --force to rotate)")
    else:
        priv = generate_keypair()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(priv, indent=1), encoding="utf-8")
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass
        print(f"wrote private key to {path} (outside the repository)")
    pub = {k: priv[k] for k in ("key_id", "algorithm", "created", "modulus_bits", "e", "n")}
    PUBLIC_KEY.parent.mkdir(parents=True, exist_ok=True)
    PUBLIC_KEY.write_text(json.dumps(pub, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote public key to {PUBLIC_KEY} (key_id {pub['key_id']})")
    return 0


def sign_registry() -> int:
    path = keyfile_path()
    if not path.is_file():
        print(f"private key not found at {path}; run keygen first", file=sys.stderr)
        return 2
    priv = json.loads(path.read_text(encoding="utf-8"))
    if not PUBLIC_KEY.is_file() or json.loads(PUBLIC_KEY.read_text(encoding="utf-8")).get("key_id") != priv.get("key_id"):
        print("public key file is missing or does not match the private key; run keygen first", file=sys.stderr)
        return 2
    skills = {}
    for sj in sorted((ROOT / "skills").glob("*/source.json")):
        rec = json.loads(sj.read_text(encoding="utf-8"))
        if (rec.get("review") or {}).get("status") != "approved":
            continue
        sid = rec["id"]
        risk = rec.get("risk_class", "A")
        sha = rec["content_sha256"]
        msg = signing_message(sid, sha, risk)
        skills[sid] = {"content_sha256": sha, "risk_class": risk, "signature": sign_bytes(msg, priv)}
    data = {
        "version": 1,
        "algorithm": ALGORITHM,
        "key_id": priv["key_id"],
        "generated": dt.date.today().isoformat(),
        "count": len(skills),
        "skills": skills,
    }
    REGISTRY.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(f"signed {len(skills)} approved skills with key {priv['key_id']} -> {REGISTRY.relative_to(ROOT)}")
    return 0


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if args[0] == "keygen":
        return keygen("--force" in args[1:])
    if args[0] == "sign":
        return sign_registry()
    if args[0] == "verify":
        from_verify(args[1:])
    print(__doc__)
    return 2


ASSET_EXT = {".gif", ".ico", ".jpeg", ".jpg", ".otf", ".png", ".ttf", ".webp", ".woff", ".woff2"}
BINARY_MAGIC = (b"MZ", b"\x7fELF", b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"PK\x03\x04", b"\x1f\x8b", b"Rar!", b"7z\xbc\xaf")
CREDITS_MARKER = b"Listed by Darts, a free, non-commercial collection:"


def skill_folder_hash(folder: Path) -> str:
    """Content hash matching scan_skill.py (root source.json and Python bytecode excluded; generated CREDITS.txt ignored)."""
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


def from_verify(args: list[str]) -> None:
    """Minimal folder verify (the CLI does the full job; this is for maintainers)."""
    if len(args) != 1:
        print("usage: sign_registry.py verify <id|folder>", file=sys.stderr)
        raise SystemExit(2)
    target = args[0]
    pub = json.loads(PUBLIC_KEY.read_text(encoding="utf-8"))
    reg = json.loads(REGISTRY.read_text(encoding="utf-8"))
    if pub.get("key_id") != reg.get("key_id"):
        print(f"key mismatch: public key {pub.get('key_id')} != registry {reg.get('key_id')}", file=sys.stderr)
        raise SystemExit(1)
    folder = (ROOT / target) if not Path(target).is_absolute() else Path(target)
    if folder.is_dir():
        sid = folder.name
        entry = reg["skills"].get(sid)
        if not entry:
            print(f"{sid}: not in the signed registry", file=sys.stderr)
            raise SystemExit(1)
        sha = skill_folder_hash(folder)
        risk = entry["risk_class"]
        if sha != entry["content_sha256"]:
            print(f"{sid}: hash mismatch (folder {sha[:12]}... != registry {entry['content_sha256'][:12]}...)", file=sys.stderr)
            raise SystemExit(1)
    else:
        sid = target
        entry = reg["skills"].get(sid)
        if not entry:
            print(f"{sid}: not in the signed registry", file=sys.stderr)
            raise SystemExit(1)
        sha, risk = entry["content_sha256"], entry["risk_class"]
    ok = verify_bytes(signing_message(sid, sha, risk), entry["signature"], pub)
    if ok and entry["content_sha256"] == sha and entry["risk_class"] == risk:
        print(f"{sid}: signature OK (key {pub['key_id']})")
        raise SystemExit(0)
    print(f"{sid}: SIGNATURE INVALID", file=sys.stderr)
    raise SystemExit(1)


if __name__ == "__main__":
    sys.exit(main())
