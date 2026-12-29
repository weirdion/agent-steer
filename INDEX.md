# Index

**On boot, read only this INDEX, everything under `spine/`, and `preferences/collaboration.md`. Do not read the rest of `ways-of-working/`, `adoption/`, `tools/` or `exemplars.md` until a hook below matches the task in front of you.** The frugal path is the default, not a choice. The spine and the operator's preferences apply to every turn, so they load always. The rest loads on relevance, one file at a time, when its hook fires. Reading the whole steer up front is the failure this index exists to prevent. It inflates every boot with content that the task does not need, and an agent that reads everything loses half of it by mid-session.

A hook names when to load a file, not what the file says. Keep it to the trigger.

## Spine — load always

| Topic | Hook |
|---|---|
| [spine/principles.md](spine/principles.md) | Engineering principles for any code and any stack. |
| [spine/conduct.md](spine/conduct.md) | How the agent behaves, every turn. |

## Ways of working — load on relevance

| Topic | When to load |
|---|---|
| [ways-of-working/boot-contract.md](ways-of-working/boot-contract.md) | Setting up or changing a project's read-first sequence, or resuming after context compaction. |
| [ways-of-working/knowledge-layers.md](ways-of-working/knowledge-layers.md) | Deciding where a piece of knowledge belongs, or updating any layer. Also before writing anything that must not be committed. |
| [ways-of-working/workflow.md](ways-of-working/workflow.md) | Taking on a non-trivial task, or before any commit or push. |
| [ways-of-working/verification.md](ways-of-working/verification.md) | Claiming that something works, or tracking what the agent cannot confirm itself. |
| [ways-of-working/parallel-agents.md](ways-of-working/parallel-agents.md) | Before agents run in parallel, or when agents share work, context or messages. |
| [ways-of-working/self-review.md](ways-of-working/self-review.md) | Before calling non-trivial work done: code, a plan, a decision or a recommendation. |
| [ways-of-working/mutation-pass.md](ways-of-working/mutation-pass.md) | A change touches a security or state rule: check that its tests can fail. |
| [ways-of-working/security-threat-review.md](ways-of-working/security-threat-review.md) | A periodic scan of a whole system's security threats: before first production, on an architecture change, or when asked. Not for a single change. |
| [ways-of-working/writing.md](ways-of-working/writing.md) | Writing or rewriting a doc, an agent instruction, a skill, a report or a commit message. |
| [ways-of-working/memory-discipline.md](ways-of-working/memory-discipline.md) | Writing a memory, or recording a lesson or a rule after a mistake or a correction. |

## Preferences — load always

| Topic | Hook |
|---|---|
| [preferences/collaboration.md](preferences/collaboration.md) | How the operator likes to work with an agent, every turn. |

## Adoption — load when bringing a project into the practice

| Topic | When to load |
|---|---|
| [adoption/new-project.md](adoption/new-project.md) | Scaffolding a fresh repo. |
| [adoption/existing-project.md](adoption/existing-project.md) | Retrofitting a repo that already has code and history. |
| [adoption/override-convention.md](adoption/override-convention.md) | Writing a project's local agent-directory files that diverge from the steer. |

## Tools — load on relevance

Guidance for one tool that agents use, with an optional reference check for it.

| Topic | When to load |
|---|---|
| [tools/rex/README.md](tools/rex/README.md) | Before running a `rex` command. |

## Skills — check on boot, once per tool

`skills/` holds thin pointers in the open Agent Skills format (`SKILL.md`), for tools that support
personal skills. Each one points to a file in this steer; the content stays there.

**On boot**, if this tool supports personal (user-level) skills, check that each skill below is
installed in the tool's personal skills folder as a **link** into this clone. If it's missing, or
is a copy or a link to somewhere else, ask the operator once to link it, then link it. Never copy
it: a copy stops tracking the steer. If the tool can't follow links but its configuration can load
a file from a path (for example an agent definition that lists resources), point it at this
clone's files instead. If neither works, say so instead of copying. A tool's entrypoint, such as a
steering file, can be a small real file that points to the steer: only the content must not be
copied.
If the operator declines, note that in the tool's device memory so later boots don't ask again.
This is the only boot step that writes outside the project.

| Skill | Points to |
|---|---|
| [skills/full-review](skills/full-review/SKILL.md) | [ways-of-working/self-review.md](ways-of-working/self-review.md), at full depth. |
| [skills/record-lesson](skills/record-lesson/SKILL.md) | [ways-of-working/memory-discipline.md](ways-of-working/memory-discipline.md), before a lesson is recorded. |
| [skills/technical-english](skills/technical-english/SKILL.md) | [ways-of-working/writing.md](ways-of-working/writing.md), for writing and rewriting. |
| [skills/judge-brief](skills/judge-brief/SKILL.md) | [preferences/collaboration.md](preferences/collaboration.md#judge-a-brief-from-another-agent), when a brief from another agent arrives. |
| [skills/security-threat-review](skills/security-threat-review/SKILL.md) | [ways-of-working/security-threat-review.md](ways-of-working/security-threat-review.md), on the target given. |

## Reference

| Topic | When to load |
|---|---|
| [exemplars.md](exemplars.md) | You want to see the invariants realized in a real project (illustration, not template). |
