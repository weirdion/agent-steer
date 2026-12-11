# Index

**On boot, read only this INDEX and everything under `spine/`. Do not read `ways-of-working/`, `preferences/`, `adoption/`, or `exemplars.md` until a *when-this-applies* hook below matches the task actually in front of you.** The frugal path is the default, not a choice — the spine is the small always-on layer; the rest is pulled on relevance, one file at a time, when its hook fires. Reading the whole steer up front is the failure this index exists to prevent: it inflates every boot with content the current task doesn't need, and an agent that ingests everything loses half of it by mid-session.

## Spine — load always

| Topic | Hook |
|---|---|
| [spine/principles.md](spine/principles.md) | Universal engineering principles (DRY, KISS, YAGNI, single responsibility, clarity, security-as-default, document-the-why). Applies to any code, any stack. |
| [spine/conduct.md](spine/conduct.md) | How the agent behaves: verify before claiming done, surface trade-offs, ask before choosing a strategy or changing requirements, no sycophancy, no silent shortcuts. Applies to every turn. |

## Ways of working — load on relevance

| Topic | When to load |
|---|---|
| [ways-of-working/boot-contract.md](ways-of-working/boot-contract.md) | Starting a session in a project, or setting up a project's read-first sequence. |
| [ways-of-working/knowledge-layers.md](ways-of-working/knowledge-layers.md) | Deciding where a piece of knowledge belongs (durable context vs live state vs decision vs deferred work vs memory), or updating any of them. Also before writing anything that must not be committed: it goes in the gitignored `<agent dir>/local/`. |
| [ways-of-working/workflow.md](ways-of-working/workflow.md) | Taking on a non-trivial task: how to align on large or unclear work, move from intent to shipped, and size and commit the work. |
| [ways-of-working/verification.md](ways-of-working/verification.md) | Claiming something works; tracking what still needs hands-on confirmation the agent can't perform. |
| [ways-of-working/self-review.md](ways-of-working/self-review.md) | Before calling non-trivial work done (code, a plan, a decision, a recommendation), and before committing or pushing: four reviewer-perspective passes (checks, counter-checks, devil's advocate, self-critique) scaled to the blast radius, the mutation pass on security and state rules, and the staging/push/CI checks that live outside the diff. |
| [ways-of-working/security-threat-review.md](ways-of-working/security-threat-review.md) | A periodic full scan of a system's security threats, not a per-change check: before first production, on an architecture change, or when asked. A system model built from the code, threats derived per trust boundary with STRIDE, axes as a coverage check, evidence-verified findings with severity, fix and negative test. Writes an HTML report and `findings.json` to the gitignored `local/`; re-runs update findings by stable ID. |
| [ways-of-working/writing.md](ways-of-working/writing.md) | Writing or rewriting a doc, an agent instruction, a skill, a report or a commit message: plain technical English based on ASD-STE100, and how to rewrite without changing a fact or its strength. Replies use the core rules in `preferences/collaboration.md`. |
| [ways-of-working/memory-discipline.md](ways-of-working/memory-discipline.md) | Writing a memory, or recording a lesson or adding a rule after a mistake or correction, or deciding whether a learning is about this project or about the operator (and belongs in the steer's preferences instead). |

## Preferences — load on relevance

| Topic | When to load |
|---|---|
| [preferences/collaboration.md](preferences/collaboration.md) | Any interaction — how the operator likes options surfaced, response length, commit-message style, tone. Light enough to keep in mind throughout. |

## Adoption — load when bringing a project into the practice

| Topic | When to load |
|---|---|
| [adoption/new-project.md](adoption/new-project.md) | Scaffolding a fresh repo. |
| [adoption/existing-project.md](adoption/existing-project.md) | Retrofitting a repo that already has code and history. |
| [adoption/override-convention.md](adoption/override-convention.md) | Writing a project's local agent-directory files that diverge from the steer. |

## Skills — check on boot, once per tool

`skills/` holds thin pointers in the open Agent Skills format (`SKILL.md`), for tools that support
personal skills. Each one points to a file in this steer; the content stays there.

**On boot**, if this tool supports personal (user-level) skills, check that each skill below is
installed in the tool's personal skills folder as a **link** into this clone. If it's missing, or
is a copy or a link to somewhere else, ask the operator once to link it, then link it. Never copy
it: a copy stops tracking the steer. If the tool can't follow links, say so instead of copying.
If the operator declines, note that in the tool's device memory so later boots don't ask again.
This is the only boot step that writes outside the project.

| Skill | Points to |
|---|---|
| [skills/full-review](skills/full-review/SKILL.md) | [ways-of-working/self-review.md](ways-of-working/self-review.md): all four passes, reported in full. Same as the operator saying "full review". |
| [skills/record-lesson](skills/record-lesson/SKILL.md) | [ways-of-working/memory-discipline.md](ways-of-working/memory-discipline.md): find a lesson's cause before recording it, and amend before adding. Fires on its own when an agent is about to save a memory or add a rule. |
| [skills/technical-english](skills/technical-english/SKILL.md) | [ways-of-working/writing.md](ways-of-working/writing.md): write or rewrite text in plain technical English, with every fact kept at its strength. Fires on its own when an agent writes or rewrites docs or instructions. |
| [skills/security-threat-review](skills/security-threat-review/SKILL.md) | [ways-of-working/security-threat-review.md](ways-of-working/security-threat-review.md): the full review on the target given. Same as the operator asking for a security threat review. |

## Reference

| Topic | When to load |
|---|---|
| [exemplars.md](exemplars.md) | You want to see the invariants realized in a real project (illustration, not template). |
