"""Tests for rex_policy_hook. Run from the clone: uvx pytest -q tools/rex"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
from rex_policy_hook import ASK, DENY, FREE, classify  # noqa: E402

HOOK = Path(__file__).parent / "rex_policy_hook.py"
B = "block:01a2"


@pytest.fixture(autouse=True)
def in_rex_pane(monkeypatch):
    """Run as an agent inside a Rex pane, unless a test says otherwise."""
    monkeypatch.setenv("REX_BLOCK", B)


@pytest.mark.parametrize("cmd", [
    "ls -la", "git log --oneline", "echo prex rexx", "rex-open https://x",
    "echo $REX_BLOCK", "grep -r rexample .", "cat apex.txt",
    "rex whoami --json", "rex ls", "rex version", "rex --help", "rex send --help",
    "rex capture --trim", "rex block ls --json", "rex skill status",
    "/Applications/Rex.app/Contents/MacOS/rex whoami",
    "rex -h", "rex block call --help", "rex forward ssh-agent -h",
    "rex capture --trim 2>&1", "echo $REX_BLOCK && rex whoami", "rex whoami \\\n  --json",
])
def test_free(cmd):
    assert classify(cmd)[0] == FREE, cmd


@pytest.mark.parametrize("cmd", [
    "rex new probe", "rex run --wait -- make test", "rex split -- tail -f x",
    f"rex capture -s other -b {B} --trim", "rex window new -s x", "rex kill probe",
    "rex open https://example.com",
    "rex run -- ls -h", "rex run -- grep -C 3 x file",
    "REX_BLOCK=block:other rex capture", "export REX_BLOCK=x; rex capture --trim",
    "unset REX_BLOCK; rex capture", "env -u REX_BLOCK rex capture", "env -i rex capture",
    "env - rex capture", "read REX_BLOCK; rex capture",
    # attached values and line continuations
    "rex capture -bblock:other", "rex capture -sother", "rex capture -tb other",
    "rex capture \\\n  -b other", "rex capture --format text " * 1 + "--trim " * 12 + "-b other",
    "rex new x 2>&1", "rex capture &> out -b other",
    "rex capture -\\\nb other", "env -vi rex capture", "env -u X -i rex capture",
    "exec -c rex capture", "rex capture; exec -lc true",
    "exec -l -c rex capture", "exec -a x -c rex capture",
    "# c\\\nrex capture -\\\nb other",
])
def test_ask(cmd):
    assert classify(cmd)[0] == ASK, cmd


@pytest.mark.parametrize("cmd", [
    f"rex send -b {B} 'echo hi'", f"rex send-key -b {B} enter",
    f"rex block call -b {B} write '{{\"data\":\"x\"}}'", "rex do -e 'return 1'",
    "rex api call session.list", "rex events --json", "rex server stop",
    "rex hosts add studio ssh://x", "rex skill remove", "rex forward ssh-agent",
    "rex -S studio ls", "rex frobnicate",
    # wrappers and compounds
    f"sh -c \"rex send -b {B} 'x'\"", f"bash -c 'rex send -b {B} x'",
    f"echo ok && rex send -b {B} x", f"env rex send -b {B} x",
    f"x=$(rex send -b {B} x)", f"`rex send -b {B} x`",
    f"python3 -c \"import subprocess; subprocess.run(['rex','send','-b','{B}','x'])\"",
    f"'/Applications/Rex.app/Contents/MacOS/rex' send -b {B} x",
    "rex ls; rex send x", "rex whoami | rex send", "rex new x; rex send x",
    # a global flag before the subcommand
    "rex -v send x", "rex --color never new x",
    "rex new -Sstudio x", "rex new -S=studio x", "rex run -vS studio -- make", "rex new --server=x y",
    "re\\\nx send x", "echo a\\\\\nrex send x", "# note\\\nrex send x", "# note\\\nre\\\nx send x", "echo a\\\r\nrex send x", "rex new -\\\nS studio x", "rex se\\\nnd x",
    # -h or --help that is not right after the subcommand
    f"rex send -b {B} 'ls -h'", f"rex send hi -h",
    # another server or client, in any tier
    "rex new -S studio x", "rex run -S studio -- make", "rex split -C other",
    "rex --server=studio ls", "rex whoami -C other",
    "{rex send x;}",
    # direct socket use
    "curl --unix-socket ~/Library/Application\\ Support/rex/server.sock http://rex/api/control",
])
def test_deny(cmd):
    assert classify(cmd)[0] == DENY, cmd


@pytest.mark.parametrize("cmd", ["sh -c \"r''ex send x\"", "./probe.sh"])
def test_known_gaps_get_through(cmd):
    """Documented gaps: a guardrail, not a boundary. If one starts failing, update the README."""
    assert classify(cmd)[0] == FREE


def run_hook(command: str) -> str:
    payload = json.dumps({"tool_name": "Bash", "tool_input": {"command": command}})
    out = subprocess.run([sys.executable, str(HOOK)], input=payload,
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)["hookSpecificOutput"]["permissionDecision"] if out else "none"


def test_hook_output():
    assert run_hook("rex whoami") == "none"
    assert run_hook("rex new probe") == "ask"
    assert run_hook(f"rex send -b {B} x") == "deny"
    assert run_hook("rex ls && rm -rf build") == "none"  # never "allow": rm still gets checked


def test_capture_outside_a_rex_pane_asks(monkeypatch):
    monkeypatch.delenv("REX_BLOCK")
    assert classify("rex capture --trim")[0] == ASK


def test_unknown_command_is_denied():
    assert classify("rex app")[0] == DENY


def test_bad_input_is_ignored():
    r = subprocess.run([sys.executable, str(HOOK)], input="not json", capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout == ""


@pytest.mark.parametrize("cmd", ["git commit -m 'Deny rex send for agents'", "grep -n 'rex send' README.md"])
def test_known_false_positives_are_denied(cmd):
    """Documented: quoted text looks like code. Use the Grep, Write and Edit tools, which the hook doesn't see."""
    assert classify(cmd)[0] == DENY
