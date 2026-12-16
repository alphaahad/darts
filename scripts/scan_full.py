"""Full automated scan of one skill folder with external engines (SAFETY.md section 9).

Usage:
    python scripts/scan_full.py <skill-folder> [--json] [--require] [--engines gitleaks,semgrep,bandit]

Runs Gitleaks (secrets), Semgrep (static analysis) and Bandit (Python security)
when they are installed, maps what they report onto the SAFETY.md section 6
rules, and merges it into the same finding shape as scan_skill.py:
{rule, check, file, line, detail, hard}.

The skill's files are read as data and its code is never run. A hit is not a
verdict: every hit must be explained by a human reviewer.

Exit codes: 0 clean, 1 hard findings, 2 --require and an engine was missing,
crashed or timed out.
Not covered here: dependency CVEs (scripts/check_osv.py), sandbox behaviour (section 10).
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ENGINES = ("gitleaks", "semgrep", "bandit")
DEFAULT_TIMEOUT = 300

# Bandit test ids that map to an automatic-rejection rule (SAFETY.md section 6).
BANDIT_RULES = {
    "B105": "R13",  # hardcoded password string
    "B106": "R13",  # hardcoded password in a function argument
    "B107": "R13",  # hardcoded password as a default argument
    "B102": "R11",  # exec
    "B307": "R11",  # eval
    "B301": "R11",  # pickle deserialisation
    "B506": "R11",  # yaml.load
    "B602": "R11",  # subprocess with shell=True
    "B604": "R11",  # shell=True
    "B310": "R12",  # urllib urlopen
}


def finding(rule: str, check: str, file: str, line: int, detail: str, hard: bool = False) -> dict:
    """Same shape as scan_skill.py findings."""
    return {"rule": rule, "check": check, "file": file, "line": line, "detail": str(detail)[:160], "hard": hard}


def status(state: str, findings: int = 0, message: str = "") -> dict:
    out = {"status": state, "findings": findings}
    if message:
        out["message"] = tail(message, 300)
    return out


def tail(text: str, limit: int = 200) -> str:
    text = " ".join(str(text or "").split())
    return text[-limit:] if len(text) > limit else text


def as_int(value) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def relpath(raw, root: Path) -> str:
    """Return a path relative to the skill folder when possible."""
    if not raw:
        return ""
    p = Path(str(raw))
    candidates = [p] if p.is_absolute() else [Path.cwd() / p, root / p]
    for cand in candidates:
        try:
            return cand.resolve().relative_to(root).as_posix()
        except (ValueError, OSError):
            continue
    return str(raw).replace("\\", "/")


def parse_json(text: str | None):
    """Parse JSON, tolerating log lines printed around the document. None if it cannot."""
    if not text or not text.strip():
        return None
    try:
        return json.loads(text)
    except (json.JSONDecodeError, ValueError):
        pass
    for opener, closer in (("{", "}"), ("[", "]")):
        start, end = text.find(opener), text.rfind(closer)
        if start != -1 and end > start:
            try:
                return json.loads(text[start:end + 1])
            except (json.JSONDecodeError, ValueError):
                continue
    return None


def run_engine(cmd: list[str], timeout: int | None) -> dict:
    """Run an engine without raising: status is 'ran', 'timeout' or 'error'."""
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=timeout)
        return {"status": "ran", "returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}
    except subprocess.TimeoutExpired:
        return {"status": "timeout", "returncode": None, "stdout": "", "stderr": f"timed out after {timeout}s"}
    except OSError as exc:  # missing binary, permission denied, ...
        return {"status": "error", "returncode": None, "stdout": "", "stderr": str(exc)}


def scan_gitleaks(root: Path, timeout: int | None) -> tuple[list[dict], dict]:
    with tempfile.TemporaryDirectory(prefix="darts-gitleaks-") as tmp:
        report = Path(tmp) / "report.json"
        cmd = ["gitleaks", "detect", "--no-git", "--source", str(root),
               "--report-format", "json", "--report-path", str(report)]
        run = run_engine(cmd, timeout)
        if run["status"] != "ran":
            return [], status(run["status"], message=run["stderr"])
        text = report.read_text(encoding="utf-8", errors="replace") if report.is_file() else ""
        data = parse_json(text)
        if data is None and text.strip() in ("", "null"):
            data = []  # nothing found
        if data is None:
            return [], status("error", message=f"report was not JSON: {tail(text)}")
        if isinstance(data, dict):
            data = data.get("findings") or []
        findings = []
        for leak in data if isinstance(data, list) else []:
            if not isinstance(leak, dict):
                continue
            rule_id = leak.get("RuleID") or "unknown-rule"
            desc = leak.get("Description") or ""
            # Never copy Match or Secret into the report: that would leak the secret again.
            findings.append(finding("R13", "gitleaks", relpath(leak.get("File"), root),
                                    as_int(leak.get("StartLine")), f"{rule_id}: {desc}", hard=True))
        # A skill-shipped config or ignore file can hide leaks from the engine.
        for name in (".gitleaks.toml", ".gitleaksignore"):
            if (root / name).exists():
                findings.append(finding("CONFIG", "gitleaks", name, 0,
                                        f"{name} can suppress gitleaks findings; review it", hard=False))
        if run["returncode"] not in (0, 1) and not findings:
            return findings, status("error", 0, f"gitleaks exited {run['returncode']}: {run['stderr']}")
        return findings, status("ok", len(findings))


def map_semgrep(check_id: str, severity: str) -> tuple[str, bool]:
    """Map a Semgrep result to a SAFETY.md rule. Unmapped results stay review-level."""
    cid = check_id.lower()
    if severity not in {"ERROR", "WARNING"}:
        return "SEMGREP", False
    if "injection" in cid or "prompt" in cid:
        return "R1-R4", True
    if any(key in cid for key in ("secret", "password", "token")):
        return "R13", True
    if any(key in cid for key in ("exec", "eval", "subprocess", "deserial")):
        return "R11", True
    if "dynamic-urllib-use-detected" in cid:
        return "R12", False
    if any(key in cid for key in ("http", "url", "network")):
        return "R12", True
    return "SEMGREP", False


def scan_semgrep(root: Path, timeout: int | None) -> tuple[list[dict], dict]:
    run = run_engine(["semgrep", "scan", "--config", "p/default", "--json", str(root)], timeout)
    if run["status"] != "ran":
        return [], status(run["status"], message=run["stderr"])
    data = parse_json(run["stdout"])
    if not isinstance(data, dict):
        return [], status("error", message=f"no JSON in semgrep output: {tail(run['stderr']) or tail(run['stdout'])}")
    findings = []
    for result in data.get("results") or []:
        if not isinstance(result, dict):
            continue
        check_id = result.get("check_id") or ""
        extra = result.get("extra") or {}
        severity = str(extra.get("severity") or "").upper()
        rule, hard = map_semgrep(check_id, severity)
        detail = f"{severity} {check_id}: {extra.get('message') or ''}".strip()
        findings.append(finding(rule, "semgrep", relpath(result.get("path"), root),
                                as_int((result.get("start") or {}).get("line")), detail, hard=hard))
    errors = data.get("errors") or []
    message = f"{len(errors)} semgrep error(s), first: {tail(str(errors[0]))}" if errors else ""
    return findings, status("ok", len(findings), message)


def scan_bandit(root: Path, timeout: int | None) -> tuple[list[dict], dict]:
    run = run_engine(["bandit", "-r", str(root), "-f", "json", "-q"], timeout)
    if run["status"] != "ran":
        return [], status(run["status"], message=run["stderr"])
    data = parse_json(run["stdout"])
    if not isinstance(data, dict):
        return [], status("error", message=f"no JSON in bandit output: {tail(run['stderr']) or tail(run['stdout'])}")
    findings = []
    for result in data.get("results") or []:
        if not isinstance(result, dict):
            continue
        test_id = result.get("test_id") or ""
        sev = str(result.get("issue_severity") or "").upper()
        rule = BANDIT_RULES.get(test_id)
        is_hard = rule is not None
        if test_id in ("B105", "B106", "B107") and sev == "LOW":
            is_hard = False
        elif test_id == "B310":
            is_hard = False
        detail = (f"{test_id} [{result.get('issue_severity') or '?'}/{result.get('issue_confidence') or '?'}]: "
                  f"{result.get('issue_text') or ''}")
        findings.append(finding(rule or "BANDIT", "bandit", relpath(result.get("filename"), root),
                                as_int(result.get("line_number")), detail, hard=is_hard))
    if run["returncode"] not in (0, 1) and not findings:
        return findings, status("error", 0, f"bandit exited {run['returncode']}: {run['stderr']}")
    return findings, status("ok", len(findings))


RUNNERS = {"gitleaks": scan_gitleaks, "semgrep": scan_semgrep, "bandit": scan_bandit}


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(
        prog="scan_full.py",
        description="Run the external skill scanners (Gitleaks, Semgrep, Bandit) over one skill folder.",
        epilog="A hit is not a verdict: every hit must be explained by a human reviewer.",
    )
    ap.add_argument("folder", help="skill folder to scan")
    ap.add_argument("--json", action="store_true", help="print the merged report as JSON")
    ap.add_argument("--require", action="store_true",
                    help="exit non-zero if a requested engine is missing, crashes or times out")
    ap.add_argument("--engines", default=",".join(ENGINES),
                    help=f"comma-separated engines to run (default: {','.join(ENGINES)})")
    ap.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT,
                    help=f"seconds per engine, 0 disables the limit (default: {DEFAULT_TIMEOUT})")
    args = ap.parse_args(argv)

    root = Path(args.folder).resolve()
    if not root.is_dir():
        ap.error(f"not a folder: {root}")
    requested = list(dict.fromkeys(e.strip().lower() for e in args.engines.split(",") if e.strip()))
    if not requested:
        ap.error("no engines requested")
    unknown = [e for e in requested if e not in ENGINES]
    if unknown:
        ap.error(f"unknown engine(s): {', '.join(unknown)} (choose from {', '.join(ENGINES)})")
    timeout = args.timeout if args.timeout > 0 else None

    def log(message: str) -> None:
        print(message, file=sys.stderr if args.json else sys.stdout)

    engines: dict[str, dict] = {}
    findings: list[dict] = []
    for name in requested:
        if shutil.which(name) is None:
            engines[name] = status("skipped", message="not installed")
            log(f"skipped: {name} not installed")
            continue
        engine_findings, engine_status = RUNNERS[name](root, timeout)
        engines[name] = engine_status
        findings.extend(engine_findings)
        if engine_status["status"] != "ok":
            note = engine_status.get("message")
            log(f"{name}: {engine_status['status']}" + (f" ({note})" if note else ""))

    hard = sum(1 for f in findings if f["hard"])
    report = {"folder": str(root), "engines": engines, "findings": findings, "hard_failures": hard}

    if args.json:
        print(json.dumps(report, indent=1, ensure_ascii=False))
        log(f"{root.name}: {len(requested)} engines, {len(findings)} hits, {hard} hard")
    else:
        ran = sum(1 for s in engines.values() if s["status"] == "ok")
        skipped = sum(1 for s in engines.values() if s["status"] == "skipped")
        print(f"{root.name}: {len(requested)} engines ({ran} ran, {skipped} skipped), "
              f"{len(findings)} hits, {hard} hard")
        for f in findings:
            print(f"  [{'HARD' if f['hard'] else 'hit '}] {f['rule']:6} {f['check']:8} "
                  f"{f['file']}:{f['line']}  {f['detail']}")

    if hard:
        return 1
    if args.require and any(s["status"] in {"skipped", "error", "timeout"} for s in engines.values()):
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
