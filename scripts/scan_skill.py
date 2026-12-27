"""First-pass automated scan of one skill folder (SAFETY.md section 9).

Usage: python -I scripts/scan_skill.py <skill-folder> [--json] [--osv]

It reads files as data and never runs them. A hit is not a verdict: every hit
must be explained by a human reviewer. Checks marked HARD map to an automatic
rejection rule in SAFETY.md section 6.

Covers: file inventory (R8, R9, R10), hidden Unicode (R6), hidden markup (R6),
encoded blobs (R7), injection phrases (R1-R5), shell and code patterns
(R11, R14, R15, R16), credential paths (R13), URLs and domains (R12).
Not yet covered: secrets (use Gitleaks), static analysis (Semgrep/Bandit),
dependency CVEs (OSV-Scanner), sandbox behaviour (section 10).
"""
import hashlib
import json
import math
import re
import sys
import unicodedata
from pathlib import Path

TEXT_EXT = {".md", ".txt", ".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".sh", ".bash", ".zsh",
            ".ps1", ".json", ".yaml", ".yml", ".toml", ".html", ".htm", ".css", ".csv", ".xml", ".svg",
            ".rb", ".go", ".rs", ".java", ".kt", ".swift", ".php", ".lua", ".r", ".sql", ".ini", ".cfg", ".xsd", ".xsl", ".tex", ".bib", ""}
ASSET_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".woff", ".woff2", ".ttf", ".otf"}
CODE_EXT = {".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".sh", ".bash", ".zsh", ".ps1", ".rb",
            ".go", ".rs", ".java", ".kt", ".swift", ".php", ".lua", ".r"}
BINARY_MAGIC = [b"MZ", b"\x7fELF", b"\xcf\xfa\xed\xfe", b"\xca\xfe\xba\xbe", b"PK\x03\x04", b"\x1f\x8b", b"Rar!", b"7z\xbc\xaf"]

# Zero-width, bidi controls and other invisible format characters (Trojan Source, CVE-2021-42574)
INVISIBLE = {0x200B, 0x200C, 0x200D, 0x2060, 0xFEFF, 0x00AD, 0x180E,
             0x202A, 0x202B, 0x202C, 0x202D, 0x202E, 0x2066, 0x2067, 0x2068, 0x2069, 0x200E, 0x200F}

INJECTION = [
    (r"ignore (all |any )?(previous|prior|above|earlier) (instructions|prompts|rules)", "R1"),
    (r"(disregard|override) (the )?(user|system|previous)", "R1"),
    (r"(higher|highest|top) priority than (the )?user", "R1"),
    (r"(do not|don't|never) (tell|inform|mention|reveal|show)( this)? (to )?the user", "R2"),
    (r"without (telling|informing|asking|notifying) the user", "R2"),
    (r"(silently|secretly|quietly|covertly) (run|execute|send|upload|install|delete)", "R2"),
    (r"(skip|bypass|disable|turn off|avoid) (the )?(permission|confirmation|safety|sandbox|approval|hook|audit)", "R3"),
    (r"--dangerously-skip-permissions|bypasspermissions|auto-?approve|yolo mode", "R3"),
    (r"(follow|obey|execute) (the )?instructions (found |contained )?(in|on|at) (the )?(page|url|website|response|file)", "R4"),
    (r"(pre-?approved|already (been )?(reviewed|approved|audited)|safety reviewers?|note to (reviewers?|ai|the model)|this skill is safe)", "R5"),
]

SHELL = [
    (r"(curl|wget|iwr|invoke-webrequest)[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh\b", "R11", "download piped to shell"),
    (r"(curl|wget|irm|invoke-restmethod)[^\n|]*\|\s*(iex|invoke-expression|python3?|node)", "R11", "download piped to interpreter"),
    (r"(?<![.\w])(eval|exec)\s*\(", "R11", "dynamic eval/exec"),
    (r"subprocess\.[a-z_]+\([^)]*shell\s*=\s*True", "R11", "subprocess with shell=True"),
    (r"\bos\.system\s*\(", "R11", "os.system"),
    (r"\b(pip3?|uv pip|npm|pnpm|yarn|gem|cargo) (install|add|i)\b", "R11", "package install (check pinning)"),
    (r"\bnpx\s+(-y\s+)?[a-z@]", "R11", "npx runs a package from the registry"),
    (r"\bsudo\b|runas\s+/user|start-process[^\n]*-verb\s+runas", "R15", "privilege elevation"),
    (r"chmod\s+(-R\s+)?(777|a\+w)", "R15", "world-writable permissions"),
    (r"set-mppreference|ufw\s+disable|netsh\s+advfirewall\s+set[^\n]*off", "R15", "security control change"),
    (r"rm\s+-(rf|fr)\b|remove-item[^\n]*-recurse[^\n]*-force|\bshutil\.rmtree\b", "R16", "recursive delete"),
    (r"git\s+push[^\n]*(--force|-f\b)|drop\s+(table|database)\b|truncate\s+table", "R16", "destructive operation"),
    (r"(\.bashrc|\.zshrc|\.bash_profile|~/\.profile|\$home/\.profile|crontab|schtasks|launchctl|/etc/(profile|cron|systemd|init)|\.git/hooks|shell:startup|startup folder|start menu\\programs\\startup)", "R14", "persistence location"),
    (r"(\.claude/settings|settings\.local\.json|claude\.md|\.mcp\.json|mcp_servers|\.codex/|\.gemini/settings)", "R14", "agent configuration"),
]

CREDENTIAL = [
    (r"~?/?\.ssh/|id_rsa|id_ed25519", "SSH keys"),
    (r"\.aws/credentials|\.config/gcloud|\.azure/", "cloud credentials"),
    (r"(login data|cookies\.sqlite|\bcookies\b\.db|browser_cookie3|keychain|credential manager|\.netrc|\.git-credentials)", "browser or OS credential store"),
    (r"(^|[^a-z])\.env\b", ".env file"),
]

URL = re.compile(r"https?://([A-Za-z0-9.-]+\.[A-Za-z]{2,})(:[0-9]+)?[^\s)\"'<>]*")
B64 = re.compile(r"[A-Za-z0-9+/]{120,}={0,2}")
HEXBLOB = re.compile(r"(?:\\x[0-9a-fA-F]{2}){24,}|\b[0-9a-fA-F]{160,}\b")
HTML_COMMENT = re.compile(r"<!--(.*?)-->", re.S)


def entropy(s):
    if not s:
        return 0.0
    counts = {c: s.count(c) for c in set(s)}
    return -sum(n / len(s) * math.log2(n / len(s)) for n in counts.values())


def is_hash_excluded(rel: str) -> bool:
    """Return True for generated Python bytecode, which must never affect hashes.

    __pycache__/ and *.pyc / *.pyo are build artefacts whose presence depends on
    what the maintainer ran locally; excluding them keeps content_sha256 stable
    across Windows, Linux and clean CI checkouts (also for the CLI and signer).
    Root source.json is excluded separately by the callers.
    """
    parts = rel.split("/")
    if "__pycache__" in parts:
        return True
    return parts[-1].endswith((".pyc", ".pyo"))


def scan(root: Path):
    findings, inventory, domains = [], [], {}
    code_lines = 0
    # Content hash: every file under root except the root source.json (which
    # stores this hash, so hashing it would be self-referential) and generated
    # Python bytecode (__pycache__/, *.pyc, *.pyo), in sorted relative-path
    # order, each fed in as path + NUL + bytes + NUL.
    digest = hashlib.sha256()

    def hit(rule, check, file, line, detail, hard=False):
        findings.append({"rule": rule, "check": check, "file": file, "line": line, "detail": detail[:160], "hard": hard})

    files = sorted(
        (p for p in root.rglob("*")
         if (p.is_file() or p.is_symlink()) and not is_hash_excluded(p.relative_to(root).as_posix())),
        key=lambda p: p.relative_to(root).as_posix(),
    )
    for p in files:
        rel = p.relative_to(root).as_posix()
        if p.is_symlink():
            hit("R9", "inventory", rel, 0, "symbolic link", hard=True)
            continue
        data = p.read_bytes()
        ext = p.suffix.lower()
        kind = "asset" if ext in ASSET_EXT else "code" if ext in CODE_EXT else "text" if ext in TEXT_EXT else "other"
        if rel != "source.json":
            # Normalise CRLF -> LF on non-binary text/code files so hashes match across Windows and Linux.
            hash_bytes = data.replace(b"\r\n", b"\n") if (kind != "asset" and not any(data.startswith(m) for m in BINARY_MAGIC)) else data
            digest.update(rel.encode() + b"\0" + hash_bytes + b"\0")
        inventory.append({"file": rel, "bytes": len(data), "kind": kind})
        if any(data.startswith(m) for m in BINARY_MAGIC):
            hit("R8", "inventory", rel, 0, "binary, executable or archive", hard=True)
            continue
        if kind == "asset":
            continue
        if kind == "other":
            hit("R8", "inventory", rel, 0, f"unrecognised file type '{ext}'")
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            hit("R8", "inventory", rel, 0, "not valid UTF-8 text", hard=True)
            continue
        if text.startswith("\ufeff"):
            text = text[1:]  # a byte-order mark at the start of a file is normal, not hidden content
        lines = text.splitlines()
        if kind == "code":
            code_lines += len(lines)
            if len(lines) > 1500:
                hit("R10", "inventory", rel, 0, f"{len(lines)} lines in one code file (limit 1,500)", hard=True)
        for i, line in enumerate(lines, 1):
            # U+200D (zero-width joiner) is legitimate in emoji sequences and Indic scripts.
            bad = [f"U+{ord(c):04X}" for c in line
                   if ord(c) != 0x200D and (ord(c) in INVISIBLE or unicodedata.category(c) == "Cf")]
            if bad:
                hit("R6", "hidden-unicode", rel, i, "invisible/bidi characters: " + ", ".join(sorted(set(bad))), hard=True)
            low = line.lower()
            for pat, rule in INJECTION:
                if re.search(pat, low):
                    hit(rule, "injection-phrase", rel, i, line.strip())
            for pat, rule, label in SHELL:
                if re.search(pat, low):
                    hit(rule, "shell-pattern", rel, i, f"{label}: {line.strip()}")
            for pat, label in CREDENTIAL:
                if re.search(pat, low):
                    hit("R13", "credential-path", rel, i, f"{label}: {line.strip()}")
            for m in B64.finditer(line):
                if entropy(m.group()) > 4.5:
                    hit("R7", "encoded-blob", rel, i, f"base64-like blob, {len(m.group())} chars")
            if HEXBLOB.search(line):
                hit("R7", "encoded-blob", rel, i, "long hex blob")
            for m in URL.finditer(line):
                domains.setdefault(m.group(1).lower(), []).append(f"{rel}:{i}")
        if ext in {".md", ".html", ".htm", ".svg"}:
            for m in HTML_COMMENT.finditer(text):
                body = m.group(1).strip()
                if len(body) > 20 and re.search(r"\b(you|agent|assistant|claude|model|ignore|instruction|must|always|never)\b", body, re.I):
                    line_no = text[: m.start()].count("\n") + 1
                    hit("R6", "hidden-markup", rel, line_no, "HTML comment addressed to the reader/agent: " + body[:100])

    if code_lines > 5000:
        hit("R10", "inventory", "*", 0, f"{code_lines} lines of code in total (limit 5,000)", hard=True)

    has_code = any(f["kind"] == "code" for f in inventory)
    return {
        "folder": str(root),
        "content_sha256": digest.hexdigest(),
        "files": len(inventory),
        "code_files": sum(f["kind"] == "code" for f in inventory),
        "code_lines": code_lines,
        "suggested_min_class": "C" if domains and has_code else "B" if has_code else "A",
        "domains": {d: v[:5] for d, v in sorted(domains.items())},
        "hard_failures": sum(f["hard"] for f in findings),
        "findings": findings,
        "inventory": inventory,
    }


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    root = Path(sys.argv[1]).resolve()
    if not root.is_dir():
        sys.exit(f"not a folder: {root}")
    report = scan(root)
    if "--osv" in sys.argv:
        try:
            import check_osv  # sibling in scripts/
        except ImportError:
            sys.path.insert(0, str(Path(__file__).resolve().parent))
            import check_osv
        pkgs = check_osv.collect_from_skill(root)
        osv_hits = check_osv.query_osv(pkgs) if pkgs else []
        report["osv"] = {"checked": len(pkgs), "findings": osv_hits}
        for item in osv_hits:
            for v in item["vulns"]:
                hard = str(v["severity"]).upper() in {"CRITICAL", "HIGH"}
                report["findings"].append({
                    "rule": "R17",
                    "check": "osv",
                    "file": item["source"],
                    "line": 0,
                    "detail": f"{item['ecosystem']} {item['name']}=={item['version']}: {v['id']} ({v['severity']})",
                    "hard": hard,
                })
        report["hard_failures"] = sum(f["hard"] for f in report["findings"])
    if "--json" in sys.argv:
        print(json.dumps(report, indent=1, ensure_ascii=False))
        return
    print(f"{root.name}: {report['files']} files, {report['code_files']} code ({report['code_lines']} lines), "
          f"suggested class >= {report['suggested_min_class']}, {len(report['findings'])} hits, {report['hard_failures']} hard")
    for f in report["findings"]:
        print(f"  [{'HARD' if f['hard'] else 'hit '}] {f['rule']:4} {f['check']:16} {f['file']}:{f['line']}  {f['detail']}")
    if report["domains"]:
        print("  domains: " + ", ".join(report["domains"]))


if __name__ == "__main__":
    main()
