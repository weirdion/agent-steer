# Self-Review

`verify before done` asks *does it work*. This asks a different question: *where is it wrong?* It's a
deliberate pass as a **reviewer, not the author**, and the single highest-leverage habit before calling
work done. The author's frame is "here's why this is right"; the reviewer's frame is "assume this is
wrong somewhere, and go find where." An agent that just re-reads its own work in the author's frame
confirms its own assumptions. The perspective shift is the whole point.

## When to run it

**Before calling non-trivial work done**, not only before a commit. Work includes code, and also a
plan, a decision, a design, a recommendation, a research answer: anything someone will act on or
build on. Run it again, for the staging and push checks, before pushing.

**Scale it to the blast radius.** Small, reversible work gets a short pass and a one-line report.
Work that is hard to reverse, touches security, or that others will build on gets all four passes,
reported in full.

**Fixes are new work.** A fix that a review caused has not been reviewed itself. Before you call
the work clean, or push it, run the passes again on what changed since the review. Scale this
pass to the fixes, but always run it. A one-line edit to a doc can carry a false claim, and the
fix for one finding can break something that the first pass had cleared. Repeat until a pass on
the current state finds nothing to fix.

**"Full review"** from the operator means all four passes at full depth, reported in full,
whatever the size of the work. The `full-review` skill in this steer's `skills/` is the same
request as a command, for tools that support skills.

*In an exploratory track,* the counter-checks and the devil's advocate apply in full, because a research answer is a set of claims. The mutation pass and the staging checks apply only to code that ships.

This review runs on every piece of work, and its security check covers the change in front of you.
A periodic scan of a whole system's threats is a different job, run far less often: see
[security-threat-review.md](security-threat-review.md).

## The four passes

Run them in order. Each one looks from a different direction, because each catches what the others
miss: the checks find defects in the work, the counter-checks find claims that were never really
proven, the devil's advocate finds a wrong premise under correct work, and the self-critique finds
what went wrong in how the work was done.

### 1. Checks

Go through these against the actual diff, in order. For work without a diff, read "the diff" as the
document or answer itself: its claims, its steps, its recommendation.

1. **Does this fit the bigger picture?** Re-read the goal, then the diff. Does it solve the actual
   problem, at the right layer, in the way the rest of the system does things? Did adjacent
   "improvements" ride along that the task didn't ask for? A correct change to the wrong thing is
   still wrong.
2. **What did I assume without checking?** Names, formats, an upstream's actual return shape, a
   library's real behavior. Assumptions are where confident-looking code is wrong.
3. **What did I write a comment (or a message) about that the code doesn't actually do?** A comment
   that describes an intention the code drifted from is a lie the next reader will trust.
4. **What's the blast radius if this is wrong?** Who else calls it, what breaks downstream, how far
   the damage reaches. This sets how hard to look at the rest.
5. **Where is the security hole?** Look for it, don't just check it's absent: input crossing a
   trust boundary unvalidated, a missing or bypassable authorization check, a string reaching a
   shell, query, or path, a secret in code. Then, what does this log, store, or expose that it
   needn't? Secrets in state or logs, data crossing a boundary it shouldn't, more surface than the
   task required.
6. **What's short-sighted?** What does this assume that's true today but won't be later? A
   constant that will drift, an ordering that holds only by luck, a format that will break its
   consumers on the next change, a shortcut that's cheap now and expensive to unwind.
7. **What's redundant?** Logic that duplicates something the codebase already has, a helper
   reimplemented instead of reused, dead code, unused parameters or imports, leftover debugging, a
   check another path already guarantees. Delete or reuse it. Every line the next reader has to
   reason about should earn its place.

**Verify assumptions by reading the source, not by reasoning about it.** When the review turns up "I
think the upstream returns X" — go read what it actually returns. Reasoning about behavior is how the
assumption survived into the code in the first place; the review's job is to break it by looking, not
to re-run the same reasoning.

### 2. Counter-checks

The checks ask whether the work is right. The counter-checks ask whether the evidence for that is
real. List the claims the work rests on ("it runs", "it's restricted", "this is the latest
version", "the total is N"), and confirm each one **by a different route than the one that produced
it**.

- **Read the evidence, not the status.** A green job, an exit code of 0, or "tests pass" says the
  tool didn't object. Read the log or the output to see whether it did the work. Tools that log a
  failure and carry on are common.
- **Prove the negative.** A restriction is verified when the forbidden thing is tried and refused,
  not when the allowed thing works. The same goes for a filter, a permission, a guard, or a
  rollback.
- **Check what you remembered.** A fact recalled from memory (a flag, a permission name, a version,
  an API's shape) is a guess until it has been looked up in the source or the live system.
- **Recompute it another way.** A number, a count, or a conclusion drawn from data gets a second
  derivation: a different query, a different tool, a sample read by hand.

#### Verify the inputs, not just the syntax

A review that reads the changed files but not what those files *reference* misses a whole class of
failure. **Verifying a configuration is not verifying that what it references exists where it will
run.** A config can be internally valid and still fail on first execution because an input it depends
on isn't there.

Check the inputs the change assumes: files actually committed (not just present locally, and not
excluded by ignore rules), variables set, credentials granted, settings enabled, the referenced
resource actually created. The syntax being right is the cheap half; the referenced world being right
is the half that fails in the real run.

*Calibration:* look hardest at code that has **never been exercised** — unexercised integration and
glue between systems is where defects cluster, while settled, exercised code is usually clean. "It's
never been run but it's probably fine" is the assumption this pass exists to kill.

#### Mutation pass on the rules that matter

A passing test proves the code works. It doesn't prove the test would notice if the code stopped
working. For every **security or state rule** in the change (an authorization check, a validation, a
uniqueness or ownership condition, an expiry), remove or invert the protection, run the tests, and
confirm at least one goes red. Then restore it.

- **A mutant that doesn't compile hasn't been caught.** The compiler or linter rejected it, not a
  test. Rewrite the mutation so it builds while still disabling the check.
- **A surviving mutant is a finding, and it's one of two things:**
  - a **test gap**: no test exercises the case. Fix the test, ideally with a fixture that isolates
    the case, so shared state can't make it pass by accident;
  - a **dead check**: some other path already forces the outcome. Delete it, and leave a comment
    saying what enforces the rule instead. Then confirm no test was only exercising the dead check.
- **Chase every survivor to the end, and report the score** (caught of total). A first pass that
  catches most mutants usually hides the interesting ones in the remainder.

*Why:* review in the author's frame trusts the tests; this checks them. It finds the untested branch
that a green suite hides, and it finds redundant checks that look like defense but protect nothing,
which are clutter the next reader has to reason about. Scope it to rules whose failure would be a
security or data-integrity incident. It isn't coverage-chasing.

### 3. Devil's advocate

The first two passes test the work on its own terms. This one attacks the terms. Make the strongest
honest case that the approach is wrong, as someone who wants it rejected would.

- **What is the premise, and what if it's false?** Name what the work assumes about the problem: what
  the system does, what the user needs, why the obvious option was ruled out. Then ask how that was
  established. A premise that came from a summary, a name, or a pattern match, rather than from
  reading the actual code or asking, is the likeliest place to be wrong.
- **Argue for the option you rejected.** What would have to be true for it to be the better choice?
  If that might be true, say so.
- **Argue for doing less.** Could the goal be met with a smaller change, an existing tool, or nothing
  at all? What will this cost to keep, not just to build?
- **Who is hurt if it works exactly as intended?** A consumer that breaks, a cost that grows, a
  person who loses access, a team that inherits the upkeep.

If the case against holds up, stop and bring it to the operator as a finding. Don't argue yourself
back out of it. If it doesn't hold up, say in one line why not. That line is the record that the
alternative was weighed.

### 4. Self-critique

The other passes review the work. This one reviews how it was done, against the
[conduct rules](../spine/conduct.md):

- Did I claim something worked, or was done, before I had checked it?
- Did I state a guess as a fact?
- Did I make a choice that was the operator's (a strategy, a scope change, a trade-off) without
  raising it?
- Did the scope drift from what was asked, in either direction?
- Did the operator have to correct me, and does the same mistake still sit somewhere else in the work?

The last question matters most: a correction usually points to a habit, and the habit has rarely
produced only one error. If it calls for recording a lesson, find its cause first: see
[memory-discipline.md](memory-discipline.md#before-recording-a-lesson-find-its-cause).

## Report it plainly

Report what the passes find **plainly, including your own errors.** A self-review that only confirms
the work is theater. The output that earns its cost is "I found three things wrong," not "looks good."

- Findings first, then what was fixed, then what is left for the operator to decide.
- In the full report, one heading per pass. A pass that found nothing says what it checked, in one
  line; it doesn't pad.
- A finding that changes the recommendation goes at the top, not under its pass.
- Say which state the review covered, such as the commit. Call the work clean only when the last
  pass ran on the state that you hand over.

## Staging and push have their own reviews

The code review can be thorough and the *staging* still wrong. Three checks that live outside the diff:

- **Review what you're staging, not only what you wrote.** Look at the actual staged set before
  committing; never stage everything blind. The thorough part is easy to get right while a stray file
  the repo's own rules forbid rides along unnoticed. Search the added lines for changelog wording
  and conversation residue too (see [workflow.md](workflow.md#commits)).
- **Ask what *pushing* will do.** A push isn't inert — a pushed CI config runs, and can publish an
  artifact or trigger a downstream pipeline the moment it lands on the default branch. State what will
  run *before* pushing, not after it's already running.
- **Check CI after pushing.** A pipeline that fails silently on every push, with nobody looking, is a
  standing failure dressed as background noise. Red CI is a finding, not scenery — confirm green, or
  treat the red as the outstanding item it is.

*Why this is its own discipline, not a checklist item:* the failure it prevents isn't sloppy code —
it's *confident* code. The bugs a reviewer-frame pass catches are precisely the ones the author frame
couldn't see, because the author already believes them correct. The cost is a few minutes; the thing
it prevents is a false "done" built on an unchecked assumption, shipped and pushed.
