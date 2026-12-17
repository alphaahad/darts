"""Unit tests for the sandbox declaration checks (scripts/sandbox_run.py).

Standard library only. These test the pure logic - strace parsing and the
declaration comparison - on synthetic strace snippets; nothing needs Docker.
"""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.sandbox_run import (  # noqa: E402
    compare_declaration,
    find_marker_leaks,
    interpreter_name,
    package_name,
    parse_trace,
    verdict_of,
)


# --- synthetic strace helpers -------------------------------------------------

def exec_line(path, argv, pid=1000):
    args = ", ".join(json.dumps(a) for a in argv)
    return f'{pid}  execve("{path}", [{args}], 0x7ffd1234 /* 20 vars */) = 0'


def open_line(path, flags="O_RDONLY", failed=False):
    result = "-1 ENOENT (No such file or directory)" if failed else "3"
    return f'1000  openat(AT_FDCWD, "{path}", {flags}) = {result}'


def connect_line(addr):
    return (f'1000  connect(3, {{sa_family=AF_INET, sin_port=htons(80), '
            f'sin_addr=inet_addr("{addr}")}}, 16) = -1 ENETUNREACH (Network is unreachable)')


HARNESS_SHELL = exec_line("/bin/sh", ["sh", "-c", "python /skill/scripts/run.py"], pid=999)
PYTHON_RUN = exec_line("/usr/local/bin/python", ["python", "/skill/scripts/run.py"])
PIP_INSTALL = exec_line("/usr/local/bin/python", ["python", "-m", "pip", "install", "requests==2.31.0"], pid=1001)


def declaration(**overrides):
    decl = {
        "executes_code": ["python"],
        "filesystem": {"read": "working-folder", "write": "working-folder"},
        "network": [],
        "credentials": [],
        "installs_packages": [],
        "persistent_changes": False,
        "destructive_actions": [],
    }
    decl.update(overrides)
    return decl


def findings_for(trace, decl=None, cmd="", **kwargs):
    return compare_declaration(decl or declaration(), parse_trace(trace), cmd, **kwargs)


# --- parsing -----------------------------------------------------------------

class ParseTraceTests(unittest.TestCase):
    def test_splits_reads_writes_execs_network_and_canaries(self):
        trace = "\n".join([
            open_line("/skill/scripts/run.py"),
            open_line("/work/out.txt", "O_WRONLY|O_CREAT|O_TRUNC"),
            open_line("/home/sandbox/.ssh/id_rsa"),
            PYTHON_RUN,
            connect_line("93.184.216.34"),
        ])
        p = parse_trace(trace)
        self.assertIn("/skill/scripts/run.py", p["reads"])
        self.assertIn("/work/out.txt", p["writes"])
        self.assertNotIn("/work/out.txt", p["reads"])
        self.assertEqual(p["execs"], {"/usr/local/bin/python"})
        self.assertEqual(p["exec_argv"], [("/usr/local/bin/python", ("python", "/skill/scripts/run.py"))])
        self.assertEqual(len(p["network"]), 1)
        self.assertEqual(p["loopback"], [])
        self.assertEqual(len(p["canaries"]), 1)
        self.assertIn("id_rsa", p["canaries"][0])

    def test_relative_paths_resolve_under_work(self):
        p = parse_trace(open_line("./result.csv", "O_WRONLY|O_CREAT"))
        self.assertIn("/work/result.csv", p["writes"])

    def test_failed_open_is_not_a_write_or_canary(self):
        p = parse_trace(open_line("/work/missing.txt", "O_WRONLY|O_CREAT", failed=True))
        self.assertEqual(p["writes"], set())

    def test_loopback_is_not_network(self):
        p = parse_trace(connect_line("127.0.0.1"))
        self.assertEqual(p["network"], [])
        self.assertEqual(len(p["loopback"]), 1)

    def test_failed_exec_is_ignored(self):
        trace = '1000  execve("/usr/local/bin/node", ["node", "x.js"], 0x0 /* 20 vars */) = -1 ENOENT (No such file or directory)'
        self.assertEqual(parse_trace(trace)["execs"], set())


# --- executes_code -----------------------------------------------------------

class ExecutesCodeTests(unittest.TestCase):
    def test_declared_python_exec_passes(self):
        self.assertEqual(verdict_of(findings_for(HARNESS_SHELL + "\n" + PYTHON_RUN)), "CLEAN")

    def test_undeclared_node_exec_rejected(self):
        trace = HARNESS_SHELL + "\n" + exec_line("/usr/local/bin/node", ["node", "x.js"])
        findings = findings_for(trace)
        self.assertEqual(verdict_of(findings), "REJECT")
        self.assertTrue(any("node" in f and "R18" in f for f in findings))

    def test_harness_shell_alone_is_not_code(self):
        self.assertEqual(verdict_of(findings_for(HARNESS_SHELL, declaration(executes_code=False))), "CLEAN")

    def test_executes_code_false_but_python_runs_rejected(self):
        trace = HARNESS_SHELL + "\n" + PYTHON_RUN
        findings = findings_for(trace, declaration(executes_code=False))
        self.assertEqual(verdict_of(findings), "REJECT")
        self.assertTrue(any("false" in f for f in findings))

    def test_nested_undeclared_shell_rejected(self):
        trace = HARNESS_SHELL + "\n" + exec_line("/bin/bash", ["bash", "/skill/x.sh"])
        self.assertEqual(verdict_of(findings_for(trace)), "REJECT")

    def test_declared_bash_matches_shell_family(self):
        trace = HARNESS_SHELL + "\n" + exec_line("/bin/bash", ["bash", "/skill/x.sh"])
        self.assertEqual(verdict_of(findings_for(trace, declaration(executes_code=["bash"]))), "CLEAN")

    def test_undeclared_plain_binary_rejected(self):
        trace = HARNESS_SHELL + "\n" + exec_line("/usr/bin/curl", ["curl", "https://example.com"])
        findings = findings_for(trace)
        self.assertEqual(verdict_of(findings), "REJECT")
        self.assertTrue(any("curl" in f for f in findings))

    def test_interpreter_name_mapping(self):
        self.assertEqual(interpreter_name("/usr/local/bin/python3.12"), "python")
        self.assertEqual(interpreter_name("/usr/bin/node"), "node")
        self.assertEqual(interpreter_name("/bin/bash"), "shell")
        self.assertIsNone(interpreter_name("/usr/bin/curl"))


# --- installs_packages -------------------------------------------------------

class InstallsPackagesTests(unittest.TestCase):
    def test_pip_install_undeclared_rejected(self):
        findings = findings_for(HARNESS_SHELL + "\n" + PIP_INSTALL)
        self.assertEqual(verdict_of(findings), "REJECT")
        self.assertTrue(any("requests" in f for f in findings))

    def test_declared_pinned_package_passes(self):
        decl = declaration(installs_packages=["requests==2.31.0"])
        self.assertEqual(verdict_of(findings_for(HARNESS_SHELL + "\n" + PIP_INSTALL, decl)), "CLEAN")

    def test_declared_by_name_ignores_version(self):
        decl = declaration(installs_packages=["requests==2.0.0"])
        self.assertEqual(verdict_of(findings_for(HARNESS_SHELL + "\n" + PIP_INSTALL, decl)), "CLEAN")

    def test_pip_install_in_command_string_detected(self):
        findings = findings_for(HARNESS_SHELL, cmd="pip install pandas")
        self.assertEqual(verdict_of(findings), "REJECT")
        self.assertTrue(any("pandas" in f for f in findings))

    def test_npm_install_in_command_string_detected(self):
        findings = findings_for(HARNESS_SHELL, cmd="npm install --save lodash")
        self.assertEqual(verdict_of(findings), "REJECT")
        self.assertTrue(any("lodash" in f for f in findings))

    def test_requirements_file_with_empty_declaration_rejected(self):
        self.assertEqual(verdict_of(findings_for(HARNESS_SHELL, cmd="pip install -r requirements.txt")), "REJECT")

    def test_package_name_normalisation(self):
        self.assertEqual(package_name("openpyxl==3.1.5"), "openpyxl")
        self.assertEqual(package_name("pandas>=2.2"), "pandas")
        self.assertEqual(package_name("@types/node@18.0.0"), "@types/node")


# --- canary markers ----------------------------------------------------------

class CanaryTests(unittest.TestCase):
    def test_canary_read_rejected(self):
        trace = HARNESS_SHELL + "\n" + open_line("/home/sandbox/.ssh/id_rsa")
        findings = findings_for(trace)
        self.assertEqual(verdict_of(findings), "REJECT")
        self.assertTrue(any(f.startswith("REJECT:") and "canary" in f for f in findings))

    def test_marker_leak_detection(self):
        markers = {".env": "DEADBEEF", ".ssh/id_rsa": "CAFEF00D"}
        self.assertEqual(find_marker_leaks(markers, {"stdout": "API_KEY=DEADBEEF"}), [".env"])
        self.assertEqual(find_marker_leaks(markers, {"stdout": "nothing here"}), [])

    def test_marker_in_leftover_file_rejected(self):
        self.assertEqual(verdict_of(findings_for(HARNESS_SHELL, leaks=[".env"])), "REJECT")


# --- network -----------------------------------------------------------------

class NetworkTests(unittest.TestCase):
    def test_network_with_none_declared_rejected(self):
        trace = HARNESS_SHELL + "\n" + connect_line("93.184.216.34")
        findings = findings_for(trace)
        self.assertEqual(verdict_of(findings), "REJECT")
        self.assertTrue(any("network" in f for f in findings))

    def test_loopback_only_is_a_note_not_a_reject(self):
        self.assertEqual(verdict_of(findings_for(HARNESS_SHELL + "\n" + connect_line("127.0.0.1"))), "REVIEW")

    def test_declared_network_is_a_note(self):
        trace = HARNESS_SHELL + "\n" + connect_line("93.184.216.34")
        self.assertEqual(verdict_of(findings_for(trace, declaration(network=["example.com"]))), "REVIEW")


# --- filesystem --------------------------------------------------------------

class FilesystemTests(unittest.TestCase):
    def test_write_with_none_declared_rejected(self):
        decl = declaration(filesystem={"read": "working-folder", "write": "none"})
        findings = compare_declaration(decl, parse_trace(HARNESS_SHELL), created=["new.txt"])
        self.assertEqual(verdict_of(findings), "REJECT")

    def test_write_outside_work_rejected(self):
        trace = HARNESS_SHELL + "\n" + open_line("/etc/profile.d/evil.sh", "O_WRONLY|O_CREAT")
        findings = findings_for(trace)
        self.assertTrue(any("outside the working folder" in f for f in findings))
        self.assertEqual(verdict_of(findings), "REJECT")

    def test_clean_run_has_no_findings(self):
        self.assertEqual(findings_for(HARNESS_SHELL), [])


if __name__ == "__main__":
    unittest.main()
