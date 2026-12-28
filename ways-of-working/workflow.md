# Workflow

How a non-trivial task moves from intent to shipped. The loop is small and always the same; the rigor scales with the stakes.

## The loop

**Assess → Plan → Implement → Verify → Document**

- **Assess** — understand the task and its context before touching code. Restate the open questions. If the work is large or its intent is unclear, settle them in rounds before you plan (see [Align before you build](#align-before-you-build)). Think about the trade-offs against the project's long-term goals, not just the immediate ask. For anything non-trivial, a behavior-driven checklist — what should be true when this is done — beats diving in.
- **Plan** — for non-trivial work, a few bullets: the approach, the seams, what you're deliberately not doing. Reflect it in live state if it spans sessions. A real fork in approach is a place to surface options and let the operator choose (see [../spine/conduct.md](../spine/conduct.md)).
- **Implement** — keep changes scoped. Small, reviewable units over big leaps. Match the surrounding code's idioms — read like the code that's already there.
- **Verify** — run the tests, run the thing, confirm it works. If you can't run it, say so and hand over concrete verification steps. See [verification.md](verification.md). Before calling non-trivial work done, and before committing it, run the reviewer-perspective passes in [self-review.md](self-review.md) — *does it work* and *where is it wrong* are different questions.
- **Document** — update the right knowledge layer (see [knowledge-layers.md](knowledge-layers.md)). Durable change → context; routine → live state. Deferrals → backlog, at the moment you defer.

The loop is a spiral, not a line: verify can send you back to implement; assess can surface a fork that changes the plan.

*In an exploratory track,* the loop holds, but Verify becomes capture: record what was tried, what happened and what it rules out (see [the exploratory notion of done](../spine/conduct.md#the-exploratory-notion-of-done)). Alignment still pays: an experiment with an unclear question gives an unclear answer.

## Align before you build

If the work is large, or its intent is unclear, close the gap between what the operator means and
what you understood before you build. Ask in rounds.

- **Ask every question that you can ask now.** These are the questions whose prerequisites are
  settled. A question that depends on an answer still open waits for a later round. Asking it now
  makes the operator guess at their own decision.
- **Give a recommended answer with each question.** The operator reacts to a proposal faster than
  to a blank page, and the proposal shows your assumptions so they can be corrected.
- **Find the facts yourself.** If the code, a doc or a tool can answer a question, look it up. Ask
  the operator only for decisions. While a lookup runs, ask the questions that do not depend on it.
- **Stop when no open decision is left.** Summarize the settled design in a few lines. Build when
  the operator confirms it.

Do not use rounds for small or clear work. There, pick the obvious default and move (see
[../spine/conduct.md](../spine/conduct.md)). Rounds are for the forks that matter.

*Why:* the most expensive error is to build the wrong thing well. The cause is a gap between what
was meant and what was understood. It is cheapest to close before the first line of code.

## Small steps, testable along the way

Don't attempt a large change all at once. Break it into steps each of which can be verified before the next. Each step should add value and be reversible. A big-bang refactor with no checkpoints is how work goes off the rails — and how an agent, mid-way, quietly substitutes an easier target.

*Why:* incremental steps keep the blast radius small and the feedback fast. When something breaks, you know which step did it. When you're interrupted, you're at a clean boundary, not mid-leap.

## Get one path working end to end before adding layers

When a system has several components stacked behind each other, get *one* request served all the way
through before building the layers behind it. Standing up the hard, unfamiliar pieces — auth, a
gateway, permissions, an external integration — for the first time *during* feature work means
debugging them blind, tangled together, with the feature's own bugs in the mix.

*Why:* the first end-to-end path is the one that flushes out the integration surprises, and it's far
cheaper to flush them out in isolation than layered under a half-built feature. A thin, complete slice
beats a wide, disconnected one.

## When to reach for a sub-agent

Default to doing the work in the **same session** — the context you've already built (the plan, what
you've read, the decisions) is exactly what the implementer needs, and a sub-agent starts cold, re-reads
that context, and pays a round trip where a same-session fix is immediate. A sub-agent earns its cost
only when **all three** hold: many unfamiliar files to survey (order ~10+), the work is mechanically
bounded (a clear, self-contained brief with little back-and-forth), and there's genuine parallelism to
exploit (the sub-agent works while this session does other work, or several run at once). Absent all three, the coordination overhead is larger than the work.

*Why:* spawning a sub-agent for work the current session could just do trades sub-second iteration for
minutes-long cold starts and loses the context that made the work cheap. Reserve it for fan-out that's
actually wide, bounded, and parallel. Several agents at once need the operator's yes first (see
[../preferences/collaboration.md](../preferences/collaboration.md#ask-before-running-agents-in-parallel)).

## Stay in scope

Do the task in front of you. Don't fold in an ambitious refactor, delete adjacent code, or "improve" things you weren't asked about because you're passing by. Opportunistic cleanup is welcome *when it's in the blast radius of the change and the operator would want it* — not as an unrequested expansion. If you find a real problem outside scope, note it (backlog, or raise it), don't silently fix it.

*Why:* scope creep turns a reviewable change into an unreviewable one, and an unrequested refactor is a decision the operator didn't get to make. The diff should match the intent.

## Commits

- One logical change per commit. Small commits over big ones. Commit at sensible boundaries — a focused unit of work — not per line, not all at the end.
- Message: short imperative title. Body only when the *why* isn't obvious from the title and diff, and then kept tight. The body explains *why*, not *what*.
- Write committed text for a reader who has only the repository. Code, and docs that describe the current state, carry no changelog ("this now…", "removed the call to…"). The diff and the history carry that. No committed text, messages and logs included, carries residue of the conversation that produced it ("as discussed", "as you asked", "verified live"). State the reason in words instead. Before committing, search your added lines for both.
- Match the repo's existing message style. Credit AI assistance with a co-author trailer where that's the repo's convention.
- Don't skip verification hooks. Don't amend or force-push what's already pushed. Commit your own focused work — don't sweep unrelated dirty files into it.

*Why one-change-per-commit:* history is read to understand how the project got here. A commit that does one thing is a legible step; a commit that does five is a wall the reader has to untangle.


### Before you commit and push

The code review can be thorough and the *staging* still wrong. Four checks that live outside the diff:

- **Review what you're staging, not only what you wrote.** Look at the actual staged set before
  committing; never stage everything blind. The thorough part is easy to get right while a stray file
  the repo's own rules forbid rides along unnoticed. Search the added lines for changelog wording
  and conversation residue too (see above).
- **Ask what *pushing* will do.** A push isn't inert — a pushed CI config runs, and can publish an
  artifact or trigger a downstream pipeline the moment it lands on the default branch. State what will
  run *before* pushing, not after it's already running.
- **Leave the merge to the operator.** If the project merges through pull requests or merge
  requests, do not merge one, and do not push to the default branch to get around it. Open the
  request, then say that it is ready. The operator merges it, even when they told you to push. A
  merge puts the change where it runs and where others build on it, and that decision is the
  operator's.
- **Check CI after pushing.** A pipeline that fails silently on every push, with nobody looking, is a
  standing failure dressed as background noise. Red CI is a finding, not scenery — confirm green, or
  treat the red as the outstanding item it is.

## When you're blocked

If the real approach is blocked, stop and surface it — the obstacle, the options, a recommendation. Don't quietly ship the easier thing (see [../spine/conduct.md](../spine/conduct.md)). Don't burn the session re-trying the same failing thing; after a genuine attempt, bring it back.
