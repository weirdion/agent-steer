# Backlog

Deferred steer work. Each entry: what it is, why it's parked, and what would pull it forward. If it isn't here and isn't in flight, it doesn't exist.

---

## Two-tier spine split (terse rules always-on + rationale on-relevance)

**What:** Split each `spine/` file into a terse always-loaded rule list and a separate on-relevance rationale file (e.g. `spine/conduct.md` keeps one-line rules; the *why*-paragraphs move to a `spine/conduct-rationale.md` pulled only when an agent must apply a rule to an edge case or is deciding whether to revise it). Roughly halves the always-on spine cost without deleting the reasoning — it moves one hop away.

**Why deferred (2026-07-20):** optimizes a cost already judged worth paying (see `decisions.md` — accept-the-spine). Doing it now is a YAGNI violation against the steer's own principles. The rationale is load-bearing — it's what lets an agent apply a rule to an unforeseen case, and what separates this steer from a cargo-cult principle list — so if this is ever done, *tier* the rationale, don't cut it.

**Pull-forward trigger:** a *gated* spine-only boot (INDEX + `spine/` only, on-relevance layers correctly not read) still measures too heavy in real use. Measure first; don't rebuild what isn't heavy.

## Periodic audit of memory and of the steer's own rules

**What:** Go through each memory entry and each steer rule, and apply the counter-example test from
`ways-of-working/memory-discipline.md` ("Before recording a lesson, find its cause"). Narrow, merge
or delete what is broader than the case that earned it. For steer rules, look hardest at two kinds:
a rule whose evidence stayed thin (its decision entry says so), and a rule that no longer prevents
anything because agents stopped making that mistake.

**Why deferred (2026-12-11):** memories and rules that misfire are already narrowed when they
misfire, through the *miscalibrated guidance* cause. Nothing shows yet that this misses over-broad
entries, and an audit costs a pass over every project's memory and the whole steer.

**Pull-forward trigger:** a memory index grows past what a boot scan reads comfortably, an
over-broad memory or rule turns up that no misfire had caught, or a change of model makes a
rule's failure mode look obsolete.

## A checker for plain technical English

**What:** A short script that flags long sentences, semicolons, em dashes and stock words in a
file, and compares a rewrite with its source for lost numbers, paths, code and hedges.

**Why deferred (2026-12-11):** skills in the steer are pointers with no code, and a script is a
new kind of artifact to maintain. The rules in `ways-of-working/writing.md` are short enough to
check by reading.

**Pull-forward trigger:** a rewrite of steer guidance loses a fact or changes a rule's strength,
and a reading check did not catch it.

## Rewrite the steer in plain technical English

**What:** Rewrite the steer's older files by `ways-of-working/writing.md`, one file per commit,
with the fact check that file describes. Do the spine last, because a change in its strength
changes every project's behavior.

**Why deferred (2026-12-11):** it touches every file, and the gain is clarity, not a fix. New and
edited text follows the rules from now on, so the old text shrinks as files are worked.

**Pull-forward trigger:** the operator asks, or an agent misreads a rule in an older file because
of how it is written.
