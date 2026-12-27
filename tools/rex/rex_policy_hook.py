#!/usr/bin/env python3
"""Claude Code PreToolUse hook for Bash: apply the Rex policy in tools/rex/README.md.

It reads the hook input on stdin and finds each place where the command runs `rex`,
including inside `sh -c`, `$(...)` and inline Python strings. It gives each one a tier:

- free:  no output, so Claude Code's own permission rules decide as usual.
- ask:   the operator is asked, even in auto mode.
- deny:  the call is refused.

The most restrictive tier wins. A subcommand that this file does not know is denied,
because Rex adds commands between releases.

The hook never answers "allow": that would approve the whole command, including any
part of it that is not Rex.

This is a guardrail against mistakes, not a boundary. A script file, an alias or a
disguised name (`r''ex`) gets past it. See the README.
"""
from __future__ import annotations

import json
import os
import re
import sys

FREE, ASK, DENY = 0, 1, 2
NAMES = {FREE: "free", ASK: "ask", DENY: "deny"}

# Read-only, and only about the agent's own place.
FREE_COMMANDS = {"whoami", "version", "help", "ls", "list", "keymap", "actions"}
FREE_PAIRS = {
    ("session", "ls"), ("session", "inspect"),
    ("window", "ls"), ("window", "inspect"),
    ("block", "ls"), ("block", "inspect"), ("block", "types"),
    ("client", "ls"), ("hosts", "list"), ("skill", "status"), ("skill", "show"),
    ("server", "status"), ("forward", "ls"), ("config", "check"), ("api", "list"),
    ("api", "describe"), ("terminfo", "status"),
}

# Start or change something the operator can see, or read another pane.
ASK_COMMANDS = {
    "new", "run", "split", "open", "cp", "kill", "wait",
    "focus", "zoom", "move", "swap", "resize",
}
ASK_PAIRS = {
    ("session", "new"), ("session", "rename"), ("session", "kill"),
    ("window", "new"), ("window", "rename"), ("window", "focus"), ("window", "close"),
    ("block", "focus"), ("block", "zoom"), ("block", "rename"), ("block", "close"),
    ("forward", "open"), ("forward", "close"),
}

# Everything else is denied, including: send, send-key, do, events, api call,
# block call/send/send-key/stream/new, server (except status), hosts (except list),
# skill setup/remove, forward new/share/ssh-agent, login-server, config reload,
# microphone, speaker.

# Flags that point a command at another pane, session, client or server.
TARGET_FLAGS = re.compile(r"(?:^|\s)(?:-[a-zA-Z]*[bswSC]|--(?:block|session|window|server|client)\b)")

# Direct use of the server, without the CLI.
SOCKET_HINTS = re.compile(r"server\.sock|REX_SERVER\s*=|/api/control|com\.superlogical\.rex")

# The backslash at the end of a line that holds a `#` comment: bash does not continue it.
COMMENT_TAIL = re.compile(r"(?m)^(?=(?:[^\n]*\s)?#)([^\n]*?)\\$")

# A command that sets, clears or reads into REX_BLOCK, or clears the environment, can point
# a bare `rex capture` at another pane. A plain `$REX_BLOCK` or `${REX_BLOCK}` only reads it.
EXPANDS_BLOCK = re.compile(r"\$\{?REX_BLOCK\}?")
# `env` or `exec` with any option can clear or change the environment of the call.
CLEARS_ENV = re.compile(r"\benv\s+-|\bexec\s+-")

# `rex` as a command word: after start, whitespace, a separator, a quote, `(`, `$(`, `{`,
# a backtick or a path slash. Not `prex`, `rex-open`, `rexx` or `$REX_BLOCK`.
REX_WORD = re.compile(r"""(?:^|(?<=[\s;&|(`'"/,\[{]))rex(?=$|[\s'"`),\]])""")
TOKEN = re.compile(r"""[^\s'"`),;&|\]]+""")


def _tokens_after(text: str, start: int) -> list[str]:
    """Return the words after a `rex` match, up to the end of that command.

    The `&` of a redirection such as `2>&1` or `&>` does not end the command.
    """
    rest = text[start:]
    end = re.search(r"(?<![<>])&(?!>)|[;|\n`]|\$\(|\)", rest)
    if end:
        rest = rest[: end.start()]
    return TOKEN.findall(rest)


GLOBAL_TARGETS = ("-S", "--server", "-C", "--client")
HELP = ("-h", "--help")
# Commands whose second word is a subcommand, as in `rex block call`.
GROUPS = {first for first, _ in FREE_PAIRS | ASK_PAIRS}


def _targets_other_server(words: list[str]) -> bool:
    """True if a word before `--` points the call at another server or client.

    This covers `-S x`, `-Sx`, `-S=x`, bundled short flags such as `-vS`, and the long forms.
    """
    for w in words:
        if w == "--":
            return False
        if w.startswith(("--server", "--client")):
            return True
        if re.fullmatch(r"-[a-zA-Z]*[SC].*", w) and not w.startswith("--"):
            return True
    return False


def _asks_for_help(words: list[str]) -> bool:
    """True only for `rex -h`, `rex CMD -h` or `rex CMD SUB -h`.

    The words lose their quotes, so a `-h` further on can be text that the call
    sends or a program that it runs, as in `rex send "ls -h"` or `rex run -- ls -h`.
    """
    if words[:1] and words[0] in HELP:
        return True
    if len(words) > 1 and words[1] in HELP and not words[0].startswith("-"):
        return True
    return len(words) > 2 and words[2] in HELP and words[0] in GROUPS and not words[1].startswith("-")


def classify_call(words: list[str]) -> tuple[int, str]:
    """Return (tier, reason) for one `rex` call, given the words after `rex`."""
    if not words:
        return FREE, "bare rex prints help"
    if _targets_other_server(words):
        return DENY, "a -S or -C flag targets another server or client"
    if _asks_for_help(words):
        return FREE, "help text"
    first = words[0]
    if first.startswith("-"):
        return DENY, f"global flag {first} before the subcommand"
    second = words[1] if len(words) > 1 and not words[1].startswith("-") else ""
    pair = (first, second)
    flags = " " + " ".join(words[1:])

    if first == "capture" or pair == ("block", "capture"):
        if TARGET_FLAGS.search(flags):
            return ASK, "capture of another pane"
        if not os.environ.get("REX_BLOCK"):
            # Without REX_BLOCK, Rex captures the focused block, which may be another pane.
            return ASK, "capture without REX_BLOCK reads the focused pane"
        return FREE, "capture of the agent's own pane"
    if pair in FREE_PAIRS or (first in FREE_COMMANDS and not second.startswith("-")):
        return FREE, f"rex {' '.join(p for p in pair if p)} is read-only"
    if pair in ASK_PAIRS or first in ASK_COMMANDS:
        return ASK, f"rex {' '.join(p for p in pair if p)} starts or changes something"
    return DENY, f"rex {' '.join(p for p in pair if p)} is not allowed for agents"


def classify(command: str) -> tuple[int, list[str]]:
    """Return the most restrictive tier in a Bash command, and the reasons for it.

    A line continuation joins two lines, also inside a word: `re\\` and `x` on the next line
    run `rex`. But bash does not join inside a comment, and an even number of backslashes
    leaves the newline. So the command is read three ways: as typed, with every
    continuation joined, and joined after the backslash at the end of each comment line is
    removed. The most restrictive reading wins.
    """
    readings = [command, _join(command), _join(COMMENT_TAIL.sub(r"\1", command))]
    return max((_classify_text(r) for r in readings), key=lambda result: result[0])


def _join(text: str) -> str:
    """Remove each backslash-newline that bash treats as a line continuation."""
    return re.sub(r"(?<!\\)((?:\\\\)*)\\\n", r"\1", text)


def _classify_text(command: str) -> tuple[int, list[str]]:
    """Classify one reading of the command."""
    tier, reasons = FREE, []
    calls_rex = REX_WORD.search(command)
    if SOCKET_HINTS.search(command):
        tier, reasons = DENY, ["direct use of the Rex server socket"]
    elif calls_rex and "REX_BLOCK" in EXPANDS_BLOCK.sub("", command):
        tier, reasons = ASK, ["the command changes REX_BLOCK"]
    elif calls_rex and CLEARS_ENV.search(command):
        tier, reasons = ASK, ["the command clears the environment"]
    for match in REX_WORD.finditer(command):
        t, why = classify_call(_tokens_after(command, match.end()))
        if t > tier:
            tier, reasons = t, [why]
        elif t == tier and t != FREE:
            reasons.append(why)
    return tier, reasons


def main() -> int:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    if data.get("tool_name") not in (None, "Bash"):
        return 0
    command = (data.get("tool_input") or {}).get("command") or ""
    tier, reasons = classify(command)
    if tier == FREE:
        return 0
    decision = "ask" if tier == ASK else "deny"
    reason = "Rex policy (agent-steer tools/rex): " + "; ".join(dict.fromkeys(reasons))
    if tier == DENY:
        reason += ". Ask the operator; an approved call is run by the operator with `!`."
    json.dump({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": decision,
        "permissionDecisionReason": reason,
    }}, sys.stdout)
    return 0


if __name__ == "__main__":
    sys.exit(main())
