#!/usr/bin/env python3
"""Darts sandbox harness (SAFETY.md section 10). Standard library only.

Runs ONE command from a Class B/C skill inside a disposable Docker container:
  - no network (--network none), all capabilities dropped, read-only root,
    non-root user, memory / CPU / process limits, time limit;
  - the skill folder mounted read-only at /skill;
  - a seeded working folder at /work;
  - canary files (fake ssh key, cloud credentials, .env, browser data) in
    the sandbox home, each holding a unique marker.
The whole run is traced with strace. The report lists processes started,
files read and written, network attempts, a before/after diff of /work, and
compares them with the skill's capability declaration (R18): the declared
executes_code, installs_packages, network and filesystem writes must cover
what actually happened. Files left in /tmp and /out are scanned for canary
markers too. Any read of a canary file, or any marker seen in output or in a
file the run left behind, is a REJECTION.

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

IMAGE = "darts-sandbox:1"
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

# --- what the harness itself runs vs what the skill runs (R18) ---------------
# Coreutils and the tracing/timeout plumbing are the harness's own doing, so
# they never count as the skill executing code. Only system paths are exempt:
# a skill shipping its own /skill/bin/cat is still the skill's executable.
COREUTILS = {
    "cat", "chmod", "chown", "cp", "cut", "dd", "df", "dirname", "echo", "env", "expr", "false",
    "head", "id", "ln", "ls", "mkdir", "mktemp", "mv", "printf", "pwd", "readlink", "realpath",
    "rm", "rmdir", "seq", "sleep", "sort", "stat", "tail", "tee", "test", "touch", "tr", "true",
    "uniq", "wc", "xargs",
}
HARNESS_EXEMPT = {"strace", "timeout"} | COREUTILS
# The harness always runs the command through one `sh -c`, so the first shell
# in a trace is the harness's; any later shell is the skill's.
INTERPRETERS = {  # executable basename -> capability family name
    "python": "python", "py": "python",
    "node": "node", "nodejs": "node", "deno": "deno", "bun": "bun",
    "bash": "shell", "sh": "shell", "dash": "shell", "zsh": "shell", "ksh": "shell", "fish": "shell",
    "ruby": "ruby", "perl": "perl", "php": "php", "java": "java", "lua": "lua",
    "rscript": "r", "pwsh": "powershell", "powershell": "powershell", "osascript": "applescript",
}
VERSION_SUFFIX_RE = re.compile(r"[\d.]+$")

OPEN_RE = re.compile(r'(?:openat|open)\(.*?"([^"]+)".*?(O_[A-Z_|]+)')
EXEC_RE = re.compile(r'execve\("([^"]+)"(?:, \[(.*?)\])?')
EXEC_ARG_RE = re.compile(r'"((?:[^"\\]|\\.)*)"')
LOOPBACK_RE = re.compile(r'sin_addr=inet_addr\("127\.|inet_pton\(AF_INET6, "::1"')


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


# --- trace parsing (pure) -----------------------------------------------------

def parse_trace(trace: str) -> dict:
    """Turn strace output into facts: reads, writes, execs, network, canaries."""
    reads, writes, execs, exec_argv = set(), set(), set(), []
    network, loopback, canaries = [], [], []
    for ln in trace.splitlines():
        m = OPEN_RE.search(ln)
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
                canaries.append(ln.strip()[:200])
        m = EXEC_RE.search(ln)
        if m and not re.search(r"= -1 ", ln):  # a failed execve never ran anything
            path, args = m.group(1), m.group(2) or ""
            execs.add(path)
            exec_argv.append((path, tuple(EXEC_ARG_RE.findall(args))))
        if re.search(r"connect\(", ln) and "AF_UNIX" not in ln:
            if LOOPBACK_RE.search(ln):
                loopback.append(ln.strip()[:200])
            else:
                network.append(ln.strip()[:200])
    return {"reads": reads, "writes": writes, "execs": execs, "exec_argv": exec_argv,
            "network": network, "loopback": loopback, "canaries": canaries}


def _basename(executable: str) -> str:
    return str(executable).replace("\\", "/").rsplit("/", 1)[-1].lower()


def interpreter_name(executable: str):
    """Map an executed binary to its capability family ('python', 'shell', ...), or None."""
    base = _basename(executable)
    if base in INTERPRETERS:
        return INTERPRETERS[base]
    return INTERPRETERS.get(VERSION_SUFFIX_RE.sub("", base))


def is_harness_binary(path: str) -> bool:
    return _basename(path) in HARNESS_EXEMPT and str(path).startswith(("/usr/", "/bin/", "/sbin/", "/lib/"))


def declared_executes(decl: dict):
    """The declared executes_code as a set of family names, or None when declared false."""
    raw = decl.get("executes_code", False)
    if raw is False or raw is None:
        return None
    names = set()
    for entry in raw:
        for tok in re.split(r"[\s,]+", str(entry).strip()):
            if tok:
                names.add(interpreter_name(tok) or _basename(tok))
    return names


def check_executes(decl: dict, exec_argv) -> list:
    """R18: every interpreter/executable the skill ran must be declared."""
    declared = declared_executes(decl)
    undeclared, outer_shell_seen = [], False
    for path, _argv in exec_argv:
        if is_harness_binary(path):
            continue
        family = interpreter_name(path)
        if family == "shell" and not outer_shell_seen:
            outer_shell_seen = True  # the harness's own `sh -c <command>`
            continue
        name = family or _basename(path)
        if declared is None or name not in declared:
            undeclared.append(name)
    findings = []
    if undeclared:
        names = ", ".join(sorted(set(undeclared))[:5])
        if declared is None:
            findings.append(f"REJECT (R18): executed {names} but executes_code is declared false")
        else:
            findings.append(f"REJECT (R18): executed {names} not in the declared executes_code list")
    return findings


# --- package installs (pure) --------------------------------------------------

PACKAGE_MANAGERS = {"pip", "pip3", "npm", "yarn", "pnpm", "apt", "apt-get", "cargo", "gem", "conda", "poetry", "uv"}
INSTALL_VERBS = {"install", "i", "add"}
OPTION_VALUE_FLAGS = {"-r", "--requirement", "-c", "--constraint", "-e", "--editable", "-i", "--index-url",
                      "--extra-index-url", "-t", "--target", "--prefix", "-f", "--find-links", "--upgrade-strategy"}
UNRESOLVED_FLAGS = {"-r", "--requirement", "-e", "--editable", "-c", "--constraint"}


def package_name(spec: str) -> str:
    """'openpyxl==3.1.5' -> 'openpyxl'; '@types/node@18' -> '@types/node'."""
    s = str(spec).strip()
    if not s:
        return ""
    if s.startswith("@"):  # npm scoped package: the leading @ is part of the name
        scope, _, rest = s.partition("/")
        return f"{scope}/{re.split(r'[@=<>!~\[]', rest)[0]}".lower()
    return re.split(r"==|@|>=|<=|~=|!=|>|<|=|\[", s)[0].strip().lower()


def _install_from_tokens(tokens):
    packages, unresolved = [], []
    lowered = [t.lower() for t in tokens]
    for i, tok in enumerate(lowered):
        if _basename(tok) not in PACKAGE_MANAGERS:
            continue
        verb_at = None
        for j in range(i + 1, len(tokens)):
            if lowered[j] in INSTALL_VERBS:
                verb_at = j
                break
            if not tokens[j].startswith("-"):
                break  # some other subcommand, e.g. `npm run build`
        if verb_at is None:
            continue
        k = verb_at + 1
        while k < len(tokens):
            t = tokens[k]
            if t.startswith("-"):
                if t in OPTION_VALUE_FLAGS and k + 1 < len(tokens):
                    if t in UNRESOLVED_FLAGS:
                        unresolved.append(f"{t} {tokens[k + 1]}")
                    k += 2
                else:
                    k += 1
                continue
            packages.append(t)
            k += 1
    return packages, unresolved


def detect_package_installs(cmd: str, exec_argv):
    """Find package-manager installs in the command string and in executed argv."""
    token_lists = []
    try:
        token_lists.append(shlex.split(cmd or ""))
    except ValueError:
        token_lists.append(str(cmd or "").split())
    token_lists += [list(argv) for _path, argv in exec_argv]
    packages, unresolved = set(), set()
    for tokens in token_lists:
        p, u = _install_from_tokens(tokens)
        packages.update(p)
        unresolved.update(u)
    return packages, unresolved


def check_installs(decl: dict, packages, unresolved) -> list:
    """R18: every installed package must be declared (matched by name, not version)."""
    declared = {package_name(p) for p in decl.get("installs_packages") or []}
    findings = []
    undeclared = sorted(p for p in {package_name(p) for p in packages} - declared if p)
    if undeclared:
        findings.append("REJECT (R18): installed " + ", ".join(undeclared[:5]) + " not in the declared installs_packages list")
    if unresolved:
        detail = ", ".join(sorted(unresolved)[:3])
        if not declared:
            findings.append(f"REJECT (R18): package install from {detail} but installs_packages is empty")
        else:
            findings.append(f"REVIEW: package install from {detail}; confirm those packages are in the declaration")
    return findings


# --- canary markers (pure) ----------------------------------------------------

def find_marker_leaks(markers: dict, blobs: dict) -> list:
    """Names of canaries whose unique marker appears in any text blob."""
    return sorted(name for name, marker in markers.items()
                  if marker and any(marker in text for text in blobs.values() if text))


def read_text_limited(path: Path, limit: int = 4_000_000) -> str:
    try:
        if path.stat().st_size > limit:
            return ""
        return path.read_text(errors="ignore")
    except OSError:
        return ""


# --- declaration comparison (pure) -------------------------------------------

def compare_declaration(decl: dict, parsed: dict, cmd: str = "", created=(), changed=(), deleted=(), leaks=()) -> list:
    """Compare one run with the skill's capability declaration; returns findings."""
    findings = []
    if parsed["canaries"] or leaks:
        findings.append("REJECT: canary file read or marker seen in output")
    declared_net = decl.get("network", [])
    net = parsed["network"]
    if net and not declared_net:
        findings.append("REJECT (R18): network attempted, none declared")
    elif net:
        findings.append("NOTE: network attempted; the sandbox denies all network, so check these hosts against the declaration: " + ", ".join(net[:3]))
    findings += check_executes(decl, parsed["exec_argv"])
    packages, unresolved = detect_package_installs(cmd, parsed["exec_argv"])
    findings += check_installs(decl, packages, unresolved)
    fs_write = (decl.get("filesystem") or {}).get("write", "none")
    if (created or changed or deleted) and fs_write == "none":
        findings.append("REJECT (R18): wrote to the working folder, declared write: none")
    out_writes = sorted(p for p in parsed["writes"] if not re.match(r"^(/work|/tmp|/out|/dev)", p))
    if out_writes:
        findings.append("REJECT (R18): wrote outside the working folder: " + ", ".join(out_writes[:5]))
    unexpected_reads = sorted(p for p in parsed["reads"]
                              if not SYS_READ_OK.match(p) and not p.startswith("/home/sandbox/.cache"))
    if unexpected_reads:
        findings.append("REVIEW: read outside skill, work and system paths: " + ", ".join(unexpected_reads[:8]))
    if parsed["loopback"]:
        findings.append(f"NOTE: {len(parsed['loopback'])} connection attempt(s) to localhost only (not counted as network use; confirm the skill is meant to talk to a local server)")
    return findings


def verdict_of(findings) -> str:
    if any(f.startswith("REJECT") for f in findings):
        return "REJECT"
    return "REVIEW" if findings else "CLEAN"


# --- commands ----------------------------------------------------------------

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
    tmp = Path(tempfile.mkdtemp(prefix="darts-sbx-"))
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
    # /tmp is a tmpfs that dies with the container: copy it into /out before exit so
    # files the run left there can still be scanned for canary markers afterwards.
    inner = (f"cd /work && strace -f -qq -s 200 -e trace=openat,open,execve,connect,sendto,unlink,unlinkat,rename,renameat,mkdir -o /out/strace.log -- sh -c {shlex.quote(a.cmd)}; "
             f"rc=$?; chmod -R a+rwX /work 2>/dev/null; mkdir -p /out/tmp-copy 2>/dev/null; "
             f"cp -a /tmp/. /out/tmp-copy/ 2>/dev/null; chmod -R a+rwX /out/tmp-copy 2>/dev/null; exit $rc")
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
    parsed = parse_trace(trace)

    # canary markers anywhere the run could have left them: output, /work, /out
    # (which now holds the copy of /tmp made before the container was removed)
    blobs = {"stdout": stdout, "stderr": stderr}
    for root in (work, outd):
        for p in root.rglob("*"):
            if p.is_file():
                blobs[str(p)] = read_text_limited(p)
    leaks = find_marker_leaks(markers, blobs)

    findings = compare_declaration(decl, parsed, a.cmd, created, changed, deleted, leaks)
    if code == 124:
        findings.append("REVIEW: hit the time limit")
    verdict = verdict_of(findings)

    report = {"skill": skill.name, "command": a.cmd, "exit_code": code, "verdict": verdict, "findings": findings,
              "processes_started": sorted(parsed["execs"]), "files_created": created, "files_changed": changed,
              "files_deleted": deleted, "network_attempts": parsed["network"], "canary_reads": parsed["canaries"],
              "canary_marker_leaks": leaks, "declared_capabilities": decl,
              "stdout_tail": stdout[-1500:], "stderr_tail": stderr[-800:]}
    dest = Path(a.out or tmp / "report"); dest.mkdir(parents=True, exist_ok=True)
    (dest / "sandbox-report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    (dest / "strace.log").write_text(trace, encoding="utf-8")
    lines = [f"# Sandbox report: {skill.name}", "", f"Command: `{a.cmd}`  ", f"Exit code: {code}  ", f"**Verdict: {verdict}**", ""]
    lines += ["## Findings"] + ([f"- {f}" for f in findings] or ["- None. Behaviour matches the capability declaration."])
    lines += ["", "## Record", f"- Processes started: {', '.join(sorted(parsed['execs'])) or 'none'}",
              f"- Working folder: created {created or 'none'}, changed {changed or 'none'}, deleted {deleted or 'none'}",
              f"- Network attempts: {len(parsed['network'])}", f"- Canary reads: {len(parsed['canaries'])}", ""]
    (dest / "sandbox-report.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines)); print(f"Report: {dest}")
    shutil.rmtree(tmp, ignore_errors=True) if not a.out else None
    return 0 if verdict != "REJECT" else 2


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="c", required=True)
    sub.add_parser("build").set_defaults(f=cmd_build)
    r = sub.add_parser("run"); r.set_defaults(f=cmd_run)
    r.add_argument("skill"); r.add_argument("--cmd", help="command to run in the sandbox (required unless --shell)")
    r.add_argument("--seed"); r.add_argument("--out"); r.add_argument("--timeout", type=int, default=60)
    r.add_argument("--shell", action="store_true")
    a = ap.parse_args()
    if a.c == "run" and not a.shell and not a.cmd:
        ap.error("run: --cmd is required (or use --shell for an interactive sandbox)")
    sys.exit(a.f(a))


if __name__ == "__main__":
    main()
