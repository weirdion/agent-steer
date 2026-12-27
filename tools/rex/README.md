# Rex

Rex is a terminal and multiplexer. Its server can create panes, run programs, type into any pane
and read the screen of any pane. Every process that runs as the operator's user can use it. An agent
that runs `rex` can therefore act in the operator's other sessions, including other agents' sessions.

The agent keeps these rules. Hooks and deny rules catch mistakes, but a script, an alias or a
disguised name gets past them, so they are not a boundary.

## Tiers

| Tier | Commands | Rule |
|---|---|---|
| Free | `whoami`, `version`, `help`, `ls`, `list`, `keymap`, `actions`. `-h` or `--help` on any command. `capture` of the agent's own pane, which needs `REX_BLOCK` to be set. The read-only subcommands: `ls` and `inspect` of `session`, `window`, `block` and `client`, `block types`, `hosts list`, `skill status`, `skill show`, `server status`, `forward ls`, `config check`, `api list`, `api describe`, `terminfo status` | Act |
| Ask | `new`, `run`, `split`, `open`, `cp`, `kill`, `wait`. The layout commands `focus`, `zoom`, `move`, `swap`, `resize`. `capture` of another pane, or without `REX_BLOCK`. `new`, `rename`, `kill` of a session. `new`, `rename`, `focus`, `close` of a window. `focus`, `zoom`, `rename`, `close` of a block. `forward open`, `forward close` | Give the exact command, and wait for the operator's yes |
| Operator only | Every other command, including `send`, `send-key`, `do`, `events`, `api call`, `block call`, `block new`, the other `server`, `hosts`, `skill` and `forward` subcommands, and any call with `-S` or `-C` | Do not run it. Give the operator the exact command to run themselves |

- **Never type into a pane that runs an agent**, unless the operator approved that one message
  for that one pane. An approval covers one message. It does not cover the next one, or another
  pane.
- **Never get a refused command done another way.** Do not use a shell wrapper, a script, another
  language, the server socket or `block call` to do what a refused command does.
- **Read another pane only with approval.** A pane can show secrets, and another agent's work.
- **Prefer the agent's own command tool.** Use it to run a command, not `rex run`, unless the
  operator wants the command in a pane that they can watch.
- **A command that this file does not name is operator only.** Rex adds commands between releases.
  A new command is refused until this file names it.

These tiers were checked against Rex 1.0.1. After a Rex update, compare `rex --help` with the table.

## Enforcement

If the agent's tool can check a command before it runs, add a check that applies the tiers. Also
put the operator-only commands on a deny list, so that they stay refused if the check does not
run. This folder holds one such check for Claude Code. Other tools can use it as a reference.

- `rex_policy_hook.py`: a pre-command hook. It finds `rex` calls inside shell wrappers, compound
  commands and inline code, and the most restrictive tier wins. It never approves a command,
  because that would also approve the rest of the command.
- `test_rex_policy_hook.py`: its tests, including the known gaps below. Run
  `uvx pytest -q tools/rex` from the clone after a change.
- `settings.json`: the hook entry and the deny list. Merge it into the tool's user settings. Do
  not replace those settings with it.

Link the hook into the tool's hooks folder, for example
`~/.claude/hooks/rex_policy_hook.py` to this clone's `tools/rex/rex_policy_hook.py`. Do not copy it:
a copy stops tracking the steer.

Keep Rex's own agent setup (`rex skill setup`), which tells the agent which pane is its own. If the
guide that it prints conflicts with this file, this file wins.

After setup, check that `rex whoami` runs, that `rex new x` asks, and that `rex send x` is refused.

## Known gaps in a text check

- **Gets through:** a script file that calls `rex`, a disguised name such as `r''ex`, and a program
  that calls Rex itself.
- **Refused by mistake:** quoted text that contains a refused command, for example a commit
  message or a search pattern, and a `-S` or `-C` flag that belongs to the program which `rex run`
  starts without `--`. Use a tool that does not pass through the shell, a message file, or put `--`
  before the program.
