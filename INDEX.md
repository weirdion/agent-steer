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
| [ways-of-working/knowledge-layers.md](ways-of-working/knowledge-layers.md) | Deciding where a piece of knowledge belongs (durable context vs live state vs decision vs deferred work vs memory), or updating any of them. |
| [ways-of-working/workflow.md](ways-of-working/workflow.md) | Taking on a non-trivial task: how to move from intent to shipped, and how to size and commit the work. |
| [ways-of-working/verification.md](ways-of-working/verification.md) | Claiming something works; tracking what still needs hands-on confirmation the agent can't perform. |
| [ways-of-working/self-review.md](ways-of-working/self-review.md) | Before calling non-trivial work done (code, a plan, a decision, a recommendation), and before committing or pushing: four reviewer-perspective passes (checks, counter-checks, devil's advocate, self-critique) scaled to the blast radius, the mutation pass on security and state rules, and the staging/push/CI checks that live outside the diff. |
| [ways-of-working/memory-discipline.md](ways-of-working/memory-discipline.md) | Writing a memory, or deciding whether a learning is about this project or about the operator (and belongs in the steer's preferences instead). |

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

## Reference

| Topic | When to load |
|---|---|
| [exemplars.md](exemplars.md) | You want to see the invariants realized in a real project (illustration, not template). |
