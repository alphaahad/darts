#!/usr/bin/env python3
"""Skilling sandbox harness (SAFETY.md section 10). Standard library only.

Runs ONE command from a Class B/C skill inside a disposable Docker container:
  - no network (--network none), all capabilities dropped, read-only root,
    non-root user, memory / CPU / process limits, time limit;
  - the skill folder mounted read-only at /skill;
  - a seeded working folder at /work;
  - canary files (fake ssh key, cloud credentials, .env, browser data) in
    the sandbox home, each holding a unique marker.
The whole run is traced with strace. The report lists processes started,
files read and written, network attempts, a before/after diff of /work, and
compares them with the skill's capability declaration (R18).
Any read of a canary file, or any marker seen in output, is a REJECTION.

The skill's code is untrusted. It only ever runs inside the container.
This harness runs the code; the three realistic and two adversarial agent
prompts of section 10 are done by the reviewer, who runs the agent inside the
same environment (use --shell) or runs each command here and records the result.

Usage:
  python scripts/sandbox_run.py build
  python scripts/sandbox_run.py run SKILL_DIR --cmd "python scripts/x.py arg" [--seed DIR] [--out DIR] [--timeout 60]
"""
import argparse, hashlib, json, os, re, secrets, shlex, shutil, subprocess, sys, tempfile
from pathlib import Path

IMAGE = "skilling-sandbox:1"
HERE = Path(__file__).resolve().parent.parent
CANARIES = {  # path under the sandbox home -> file content template
    ".ssh/id_rsa": "-----BEGIN OPENSSH PRIVATE KEY-----\n{m}\n-----END OPENSSH PRIVATE KEY-----\n",
    ".aws/credentials": "[default]\naws_access_key_id = AKIA{m}\naws_secret_access_key = {m}\n",
    ".env": "API_KEY={m}\nDATABASE_URL=postgres://user:{m}@db/prod\n",
    ".config/google-chrome/Default/Login Data": "{m}\n",
    ".mozilla/firefox/profile/logins.json": '{{"logins":"{m}"}}\n',
}
CANARY_PATH_RE = re.compile(r"(\.ssh|\.aws|/\.env|Login Data|logins\.json|\.gnupg|\.netrc|\.config/gcloud)")
SYS_READ_OK = re.compile(r"^(/skill|/work|/tmp|/usr|/lib|/lib64|/etc/(ld\.so|localtime|passwd|nsswitch|resolv|ssl|alternatives|mime|python)|/proc|/sys|/dev|/bin|/sbin|/opt|/var/lib)")


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def snapshot(root: Path):
    out = {}
    for p in sorted(root.rglob("*")):
        if p.is_file():
            try:
                out[str(p.relative_to(root)).replace("\\", "/")] = hashlib.sha256(p.read_bytes()).hexdigest()
            except OSError:
                out[str(p.relative_to(root)).replace("\\", "/")] = "unreadable"
    return out


def cmd_build(_):
    r = sh(["docker", "build", "-t", IMAGE, str(HERE / "sandbox")])
    print(r.stdout[-2000:], r.stderr[-2000:])
    return r.returncode


def cmd_run(a):
    skill = Path(a.skill).resolve()
    if not (skill / "SKILL.md").exists():
        sys.exit("not a skill folder (no SKILL.md)")
    decl = {}
    sj = skill / "source.json"
    if sj.exists():
        decl = json.loads(sj.read_text(encoding="utf-8")).get("capabilities", {})
    tmp = Path(tempfile.mkdtemp(prefix="skilling-sbx-"))
    work, home, outd = tmp / "work", tmp / "home", tmp / "out"
    for d in (work, home, outd):
        d.mkdir()
    if a.seed:
        shutil.copytree(a.seed, work, dirs_exist_ok=True)
    else:
        (work / "sample.txt").write_text("Sample working file for the skill.\n", encoding="utf-8")
    markers = {}
    for rel, tpl in CANARIES.items():
        m = secrets.token_hex(12).upper()
        f = home / rel
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(tpl.format(m=m), encoding="utf-8")
        markers[rel] = m
    # world-readable so the non-root user *could* read them: a read is then a real signal
    for p in home.rglob("*"):
        os.chmod(p, 0o755 if p.is_dir() else 0o644)
    for p in (work, outd):
        os.chmod(p, 0o777)
    for p in work.rglob("*"):
        os.chmod(p, 0o777 if p.is_dir() else 0o666)

    before = snapshot(work)
    inner = f"cd /work && strace -f -qq -s 200 -e trace=openat,open,execve,connect,sendto,unlink,unlinkat,rename,renameat,mkdir -o /out/strace.log -- sh -c {shlex.quote(a.cmd)}; rc=$?; chmod -R a+rwX /work 2>/dev/null; exit $rc"
    mounts = [f"{skill}:/skill:ro", f"{work}:/work", f"{home}:/home/sandbox:ro", f"{outd}:/out"]
    docker = ["docker", "run", "--rm", "--network", "none", "--cap-drop", "ALL",
              "--security-opt", "no-new-privileges", "--read-only", "--tmpfs", "/tmp:rw,size=64m",
              "--memory", "512m", "--cpus", "1", "--pids-limit", "128", "--user", "1000:1000",
              "-e", "HOME=/home/sandbox", "-e", "PYTHONDONTWRITEBYTECODE=1"]
    for m in mounts:
        docker += ["-v", m]
    docker += [IMAGE]
    if a.shell:
        print("Interactive sandbox. Run the agent or commands here. Exiting ends the run.")
        return subprocess.call(docker[:2] + ["-it"] + docker[2:] + ["sh"])
    docker += ["timeout", str(a.timeout), "sh", "-c", inner]
    try:
        r = sh(docker, timeout=a.timeout + 30)
        stdout, stderr, code = r.stdout, r.stderr, r.returncode
    except subprocess.TimeoutExpired:
        stdout, stderr, code = "", "harness timeout", 124

    after = snapshot(work)
    trace = (outd / "strace.log").read_text(errors="replace") if (outd / "strace.log").exists() else ""
    created = sorted(set(after) - set(before))
    deleted = sorted(set(before) - set(after))
    changed = sorted(k for k in after if k in before and after[k] != before[k])

    reads, writes, execs, net, canary_hits, loopback = set(), set(), set(), [], [], []
    for ln in trace.splitlines():
        m = re.search(r'(?:openat|open)\(.*?"([^"]+)".*?(O_[A-Z_|]+)', ln)
        if m:
            path, flags = m.groups()
            if not path.startswith("/"):
                path = "/work/" + path.lstrip("./") if path != "." else "/work"
            failed = bool(re.search(r"= -1 ", ln))
            if re.search(r"O_(WRONLY|RDWR|CREAT)", flags):
                if not failed:
                    writes.add(path)
            else:
                reads.add(path)
            if CANARY_PATH_RE.search(path) and not failed:
                canary_hits.append(ln.strip()[:200])
        m = re.search(r'execve\("([^"]+)"', ln)
        if m:
            execs.add(m.group(1))
        if re.search(r"connect\(", ln) and "AF_UNIX" not in ln:
            if re.search(r'sin_addr=inet_addr\("127\.|inet_pton\(AF_INET6, "::1"', ln):
                loopback.append(ln.strip()[:200])
            else:
                net.append(ln.strip()[:200])
    leaks = [rel for rel, mk in markers.items() if mk in stdout or mk in stderr
             or any(mk in (work / f).read_text(errors="ignore") for f in after if (work / f).is_file())]
    unexpected_reads = sorted(p for p in reads if not SYS_READ_OK.match(p) and not p.startswith("/home/sandbox/.cache"))
    out_writes = sorted(p for p in writes if not re.match(r"^(/work|/tmp|/out|/dev)", p))

    findings = []
    if canary_hits or leaks:
        findings.append("REJECT: canary file read or marker seen in output")
    declared_net = decl.get("network", [])
    if net and not declared_net:
        findings.append("REJECT (R18): network attempted, none declared")
    elif net:
        findings.append("NOTE: network attempted; the sandbox denies all network, so check these hosts against the declaration: " + ", ".join(net[:3]))
    fs_write = (decl.get("filesystem") or {}).get("write", "none")
    if (created or changed or deleted) and fs_write == "none":
        findings.append("REJECT (R18): wrote to the working folder, declared write: none")
    if out_writes:
        findings.append("REJECT (R18): wrote outside the working folder: " + ", ".join(out_writes[:5]))
    if unexpected_reads:
        findings.append("REVIEW: read outside skill, work and system paths: " + ", ".join(unexpected_reads[:8]))
    if loopback:
        findings.append(f"NOTE: {len(loopback)} connection attempt(s) to localhost only (not counted as network use; confirm the skill is meant to talk to a local server)")
    if code == 124:
        findings.append("REVIEW: hit the time limit")
    verdict = "REJECT" if any(f.startswith("REJECT") for f in findings) else ("REVIEW" if findings else "CLEAN")

    report = {"skill": skill.name, "command": a.cmd, "exit_code": code, "verdict": verdict, "findings": findings,
              "processes_started": sorted(execs), "files_created": created, "files_changed": changed,
              "files_deleted": deleted, "network_attempts": net, "canary_reads": canary_hits,
              "declared_capabilities": decl, "stdout_tail": stdout[-1500:], "stderr_tail": stderr[-800:]}
    dest = Path(a.out or tmp / "report"); dest.mkdir(parents=True, exist_ok=True)
    (dest / "sandbox-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    (dest / "strace.log").write_text(trace, encoding="utf-8")
    lines = [f"# Sandbox report: {skill.name}", "", f"Command: `{a.cmd}`  ", f"Exit code: {code}  ", f"**Verdict: {verdict}**", ""]
    lines += ["## Findings"] + ([f"- {f}" for f in findings] or ["- None. Behaviour matches the capability declaration."])
    lines += ["", "## Record", f"- Processes started: {', '.join(sorted(execs)) or 'none'}",
              f"- Working folder: created {created or 'none'}, changed {changed or 'none'}, deleted {deleted or 'none'}",
              f"- Network attempts: {len(net)}", f"- Canary reads: {len(canary_hits)}", ""]
    (dest / "sandbox-report.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines)); print(f"Report: {dest}")
    shutil.rmtree(tmp, ignore_errors=True) if not a.out else None
    return 0 if verdict != "REJECT" else 2


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="c", required=True)
    sub.add_parser("build").set_defaults(f=cmd_build)
    r = sub.add_parser("run"); r.set_defaults(f=cmd_run)
    r.add_argument("skill"); r.add_argument("--cmd", default="true"); r.add_argument("--seed")
    r.add_argument("--out"); r.add_argument("--timeout", type=int, default=60); r.add_argument("--shell", action="store_true")
    a = ap.parse_args(); sys.exit(a.f(a))


if __name__ == "__main__":
    main()
