# Knowledge Layers

A project's durable knowledge is not one undifferentiated pile. It separates by **permanence and purpose**, and putting a fact in the wrong layer is what makes agent knowledge rot. The single most important discipline here: **durable truth and live state are different things and live in different places.**

These are **purposes, not mandatory folders.** Each names a *job* a project's knowledge has to do; how a project satisfies that job — a dedicated file, a section of a larger doc, or an existing structure that already serves the purpose — is a derivation the agent proposes, not a layout the steer imposes. A project may satisfy a purpose without a folder that shares its name, and may not need every purpose at all.

## The purposes

| Purpose | Holds | Permanence | Typical home (not required) |
|---|---|---|---|
| **Context** | What the project is, why it exists, how it's built, its load-bearing conventions | Durable; changes when the project's shape changes | indexed topic files |
| **Decisions** | Choices made, with date and rationale | Append-only; a decision is settled unless deliberately revisited | a decisions log |
| **Backlog** | Scoped-but-not-built work, each with a reason deferred and a pull-forward trigger | Durable until pulled forward or dropped | a backlog file |
| **Live state** | What just happened, what's in flight, the next step | Volatile; the top is the current handoff | a session log, newest first |
| **Needs-verification** | Shipped/designed things awaiting hands-on confirmation the agent can't perform | Volatile; cleared as items are verified | a checklist — needed only where the agent can't run the thing |
| **Memory** | Behavior-shaping lessons and operator preferences *not documented elsewhere* | Durable; corrected when contradicted | a git-tracked memory dir — see [memory-discipline.md](memory-discipline.md) |
| **Local** | Material an agent needs on this device that must never be committed: security findings, live-state snapshots, raw logs, scratch | Disposable; device-local, gone on a fresh clone. Created on first need, not at adoption | `<agent dir>/local/`, gitignored — **the one fixed name**, see [below](#local-never-committed) |

Two of these — decisions and backlog — are the ones agents most often skip, and skipping them is expensive: a settled decision gets re-debated, a parked idea gets re-scoped from cold. Read them before starting new work.

## Recognize existing homes; don't manufacture layers

When adopting a project, the agent's job is to **recognize which purposes the project already satisfies and how** — not to create a folder per purpose. A project may fold behavior-shaping lessons into its decisions log and never have a separate memory dir; it may keep deferred work inside its live-state doc; it may carry a *contract ledger*, a *domain known-issues catalog*, a *per-language steering file*, or some other knowledge type the list above doesn't name.

The steer deliberately does **not** enumerate every possible knowledge type — that list is infinite and project-specific. Instead, when the agent meets a knowledge type that doesn't map cleanly to a purpose above, it:

1. **Recognizes** it and identifies which purpose it's serving (often it's a domain-specific flavor of context, memory, or reference).
2. **Places** it — routes new knowledge of that kind to the existing home rather than inventing a parallel one.
3. **Recommends**, doesn't impose: if the type looks like it deserves formalizing (or the project would be cleaner without it), the agent proposes that to the operator and leaves the call to them.

Do not create an empty layer just because the steer names it, and do not force an existing knowledge type into a steer purpose it doesn't fit. If the same unnamed type recurs across several projects, *that's* the signal it may be a genuine invariant worth promoting into the steer — earned from evidence, not guessed (see [memory-discipline.md](memory-discipline.md) on promotion).

*Why:* the purposes are stable; the physical layout is not. An agent that creates six named folders to match the table produces empty ceremony in a project that needed three; an agent that forces a contract ledger to *be* the decisions log loses what made it useful. Recognize the job, find where it's done, keep it there.

## Local: never committed

Every other purpose is a job the project may satisfy however it likes. **Local is the exception: it has a fixed home, `<agent dir>/local/`** (for example `.agents/local/`), listed in the repository's root `.gitignore`. Most projects never need it: create it, and its ignore line, the first time an agent has something to keep that can't be committed, not as part of adoption. It holds what an agent needs to keep on this device but that must never reach the repository: anything that would grant access, expose a person or a weakness, or give away value if the repository leaked. Typical contents are security review output, snapshots of live state (CI results, alert lists), raw logs and working notes. Organize it in subfolders by purpose, for example `local/security-threat-review/`; nothing else about its layout is prescribed.

- **Prove it's ignored before writing.** Run `git check-ignore <path>` and confirm it names the path. If it doesn't, the folder isn't set up yet: add the `.gitignore` line first, as its own change.
- **It is not a secret store.** It is plain files on disk, picked up by backups and readable by any local tool. Secret values still belong in a secret store, and anything written here is redacted the way it would be anywhere else.
- **It is not shared or durable.** Another machine or a fresh clone starts without it. Anything another session, device or person needs goes to a real layer, or to the issue tracker with restricted visibility.
- **Judgments graduate; raw material stays.** A conclusion drawn from what's in `local/` ("the review found two High findings in the auth path; fixes tracked") goes into live state or decisions, written so it's safe to commit. The details it came from stay in `local/`.

*Why a fixed name:* this is a safety rule, not a layout preference. A predictable path lets every agent, skill and ignore rule agree on where uncommitted material goes, and lets an agent check the rule mechanically. When each project picks its own place, sensitive output lands wherever the tool defaulted to, one `git add .` away from a commit.

## The update trigger — the rule that keeps layers clean

When something changes, route it by significance:

- **Significant** — affects future work: a new subsystem, a convention change, an architectural shift, a decision worth referencing later. → **Update the durable context** (and log it in live state).
- **Routine** — fits existing patterns: a bug fix, a small feature, a tweak, a debugging session. → **Log it in live state only.**

When in doubt: log it, and if a future session would benefit from knowing, update context too. Don't wait to be asked to update context — that's part of doing the work, not a separate chore.

*Why the split matters:* if routine work bloats the durable context, the context stops being a reliable map — every read wades through noise. If significant changes only land in the session log, they scroll away and the next session rediscovers them by grepping prose. The trigger keeps the durable layer trustworthy and the volatile layer current.

## One home per fact; everything else is a pointer

Each fact has **exactly one home** — the layer that owns it — and every other mention points to that
home rather than restating it. A decision lives in the decisions log (or an ADR); the architecture doc
that touches it carries a one-line pointer, not a reworded copy. The moment the same fact is written out
in two places, they drift independently: an edit updates one, the other silently becomes false, and now
two sources disagree and the reader can't tell which is current.

This applies hardest to docs that **describe decisions or behavior** — they go stale silently, because
nothing errors when the code moves and the prose doesn't. Treat them with the same "verify before
recommending" discipline as code: before relying on what a doc claims, check it still matches reality.
Full text only where a fact has no other home; everywhere else, a pointer.

*Why:* duplication isn't a convenience, it's a latent inconsistency. The single-home rule is what lets a
reader trust that the one place they're looking is the place that's right.

## Live docs hold live work, not history

A live document — a working checklist, an in-flight-work list — holds only what's *active*. Its failure
mode is quiet: finished items, resolved decisions, and fixed problems accumulate until it's a history
file wearing a live doc's name, and the current state is buried in the backlog of the done. An item is
**deleted when it closes** — its durable record is the commit and the session log, not a growing tail in
the live doc. If closed items are worth keeping verbatim, move them to a separate archive; don't let them
silt up the live surface.

*Why:* the value of a live doc is that a glance shows the current state. Every closed item left in it is
noise the next reader has to filter, and enough of them turn a live instrument into an archive nobody
trusts as current.

## Defer at the moment of deferral

When you deliberately punt on something — cut from scope, blocked, judged not worth it yet — it goes in the **backlog right then**, with its shape, why it's deferred, and what would pull it forward. Not "later." Not "it's in the commit message."

*Why:* a deferral that lives only in a commit body or a session-log paragraph is invisible to the next session. It forces future-you to reconstruct what's pending by mining prose. Backlog-at-the-moment means: if it isn't tracked and isn't in flight, it doesn't exist — and that's a property you can trust.

## Live state carries the handoff — and its own corrections

The top of the session log is the current state: active work, the working agreement, the next step. Read it first; write it last.

When a later session proves an earlier entry *wrong* (a fix that didn't hold, a diagnosis that was mistaken), don't silently delete the old entry. Mark it superseded and keep it, with a pointer to what's correct now.

*Why keep the wrong turns:* the record of what you ruled out, and why, is often worth more than the answer — especially for debugging and root-cause work, where the value is "here's why the other four hypotheses were wrong," not just "here's the cause." A log that only shows the winning path invites the next session to re-explore the dead ends.

## As the logs grow

Decisions and live state only grow, and a project that lives for years reads both. Keep them easy to read, not short.

- **Point forward from a revised decision.** When a later entry revises a decision, add a one-line note to the old entry that names the new one. A reader then learns what stands without reading the whole log.
- **Index the decisions once the log outgrows one read.** One line for each decision that still stands, with its date. The entries stay as they are.
- **Move old live state out when nobody reads it.** Entries that later sessions no longer consult can move to an archive next to the log, with their superseded markers. The top stays the handoff.

*Why:* append-only keeps the reasons, and that is its value. But a log that must be read end to end to know what holds today costs more every session, and an agent that skims it misses the one revision that matters.

## Document the *why*, everywhere

Across all layers, favor the reason over the restatement. Decisions record *why this and not that*. Context explains *why it's built this way*. Commit bodies explain *why*, not *what*. The "what" is in the diff and the code; the "why" is the thing that doesn't survive unless you write it down.
