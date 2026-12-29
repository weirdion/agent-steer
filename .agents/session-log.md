# Session log

Live state for the steer itself. Newest first. Read the top first; write the top last. When a later session proves an entry wrong, mark it superseded — don't delete it.

---

## 2026-12-28 (evening) — A complexity check, and full review for every addition

`self-review.md` has a check 8 for code: is the change more complex than the problem needs. It was
tested against ten scenarios before it went in. `.agents/prompt.md` now asks for a full review of
every new or changed rule in the steer. Both decisions logged.

## 2026-12-28 (later still) — The `judge-brief` skill

`skills/judge-brief` points to the new section in `collaboration.md`, and it is listed in the INDEX
and linked on this device. A full review rewrote the section's reason and limited "decide the
details" to a brief that the operator asked to adopt. Decision logged.

**Not yet verified:** whether the skill fires on its own when a brief arrives.

## 2026-12-28 (later) — Judge a brief from another agent

`preferences/collaboration.md` now says to judge a brief from another project's agent with the
usual rigor, and not to apply it as given. Decision logged. The device memory that held this rule
for this repo only is deleted.

## 2026-12-28 — A boot prompt in `.agents/prompt.md`

`.agents/prompt.md` now holds the read order, so the generic boot paste that other projects use
works here too. `.agents/README.md` stays, as the description of the directory. The operator
confirmed that the `gh` and `glab` merge deny rules work in other projects. Branch protection on
the hosts is still not checked.

## 2026-12-27 — The operator merges

`workflow.md` now leaves the merge of a pull request or a merge request to the operator, and
forbids a push to the default branch that gets around it. Projects without requests keep a direct
push after a yes. A `.gitignore` now ignores `__pycache__/`. Decision logged.

**Not yet verified:** the device deny list for `gh` and `glab` merges has not been tested on its
own. Branch protection on the hosts was not checked. A merge done with `git push` still gets
through on the device.

## 2026-12-26 (later) — Rex rules in `tools/rex/`

From a draft by an agent in another project. `tools/` is a new top-level folder for tools that
agents use. `tools/rex/` holds the tiers for `rex` commands and a Claude Code hook with a deny list,
as a reference. The INDEX hook fires only before a `rex` command. Decision logged.

Review and four rounds of automated security review after the push closed bypasses in the hook:
help flags inside sent text, `-S` and `-C` in the ask tier, values attached to flags, line
continuations, comment lines, and commands that change `REX_BLOCK` or the environment. The hook
now reads each command three ways, and the strictest reading wins. 106 tests pass, and every
mutant was caught. Pushed at `873e50e`.

**Proposed, not ratified:** fix later findings only when a refused command gets through as free,
and list the rest as known gaps. A text check stays a guardrail, and the sandbox is the boundary.

**Not yet verified:** the operator is testing the rules with the agent-manager. Open checks: the
hook inside a real Claude Code session, the deny-list syntax `Bash(rex send:*)` on its own with the
hook removed, and how often the hook refuses a harmless command, such as a commit message that
names a refused command.

## 2026-12-26 — Ask before an action leaves the project

From a brief that an agent in another project wrote. `spine/conduct.md` now asks before an action
reaches outside the project, and `boot-contract.md` prefers a sandbox to a rule that matches command
names. The brief is deleted. Decision logged, with thin evidence.

**Not yet verified:** whether the rule stops the case it came from in a real session, and whether
a sandbox would have stopped the backup tool.

## 2026-12-12 — Review fixes before merge

A review of the 2026-12-11 work on branch `feature/guidance-gaps-and-parallel-agents` led to these fixes:
- Claims between parallel agents live where every worktree sees them, not in `local/`.
- The staging and push checks apply to every commit, and the `workflow.md` hook says so.
- The `boot-contract.md` hook no longer matches every session.
- `writing.md` no longer overstates how much of ASD-STE100 it applies.
- The sub-agent rule says what parallelism means for one sub-agent.
- The hard-checks rule has its decision entry, and two log entries are corrected.
- `scripts/check-index.sh` is removed. Decision logged.

Merged to `main`. The `record-lesson` and `technical-english` skills are linked into Claude Code's
personal skills folder.

**Not yet verified:** whether either skill fires on its own, and whether a Kiro `resources` path loads
a steer skill. No parallel run has used `parallel-agents.md`.

## 2026-12-11 (later) — Skills where links fail

The INDEX skill step now covers tools that don't follow links: point the tool's configuration at
the clone's files by path, or say so, and never copy. Kiro is the case, per open issues on
symlinked hooks, steering and skills. Decision logged.
**Not yet verified:** on the first Kiro boot, test whether a custom agent's `resources` path loads
a steer skill. If it doesn't, Kiro runs without steer skills until links work.

## 2026-12-11 (later) — Hard checks for rules that must never break

From the whole-repo review and the research on parallel agents. `boot-contract.md` says that a rule
which must never break also gets a hook or a permission rule in the tool, set up per project or
device. The steer stays guidance.

## 2026-12-11 (later) — Parallel agents

From the operator's request and external research on Claude Code, Kiro, AWS AI-DLC and community
tools. `ways-of-working/parallel-agents.md` covers one agent first, shared and per-agent layers,
write ownership, claims, channels and safety. Pointers from the INDEX and `boot-contract.md`. The
redaction rule now allows pointers between the repositories of one system. Decision logged.
**Not yet verified:** no parallel run has used it.

## 2026-12-11 (later) — Ask before running agents in parallel

At the operator's request: `collaboration.md` asks for the operator's yes before agents run in
parallel, with the count, the tasks and the rough cost. It sits in the boot set because the
decision to fan out happens before any parallel-agents guidance would load. `workflow.md`'s
sub-agent rule points to it. The same session had started three research agents in parallel
without asking, which is the case this rule covers.

## 2026-12-11 (later) — Self-review split by when each part fires

From the whole-repo review. The mutation pass moved, unchanged, to `ways-of-working/mutation-pass.md`
with its own INDEX trigger. The staging and push checks moved, unchanged, to `workflow.md` under
Commits. `self-review.md` says what a short pass usually covers, and that work between small and
large runs the passes its risk points to. It drops from 2,160 to 1,791 words.

## 2026-12-11 (later) — Exploratory notes on the correctness files

From the whole-repo review. `workflow.md`, `verification.md` and `self-review.md` each gain one line
on how they read in an exploratory track, as README constraint 7 asks.

## 2026-12-11 (later) — Rules say what earned them

From the whole-repo review. README constraint 5 names the two ways a rule enters the steer
(recurrence across projects, or the operator's ratified practice), and decision entries record
which way and the evidence so far. Today's decisions carry evidence lines, and the three rules from
the outside pack have their own entry. The audit in `backlog.md` now covers the steer's rules too.

## 2026-12-11 (later) — Adoption homes on first need

From the whole-repo review. `adoption/new-project.md` creates each knowledge home when it first has
content, not as a scaffold. The local path to the steer in a project's boot doc stays, for the
reason in `decisions.md`. Decision logged.

## 2026-12-11 (later) — Guidance for logs that grow

From the whole-repo review. `knowledge-layers.md` gains "As the logs grow": point forward from a
revised decision, index the decisions once the log outgrows one read, and move old live state to
an archive when nobody reads it. The steer's own revised decisions now carry forward pointers.
Its decisions log still reads in one pass, so it has no index yet.

## 2026-12-11 (later) — Boot set made honest; hooks trimmed

From a whole-repo review. `preferences/collaboration.md` now loads at boot with the spine, as it
already did in practice. INDEX hooks hold only the trigger. Boot is 3,336 words, down from 3,568.
The README's layer count is corrected. Decision logged.

## 2026-12-11 (later) — A consistency check for the INDEX

Fourth gap. `scripts/check-index.sh` fails when a guidance file or a skill has no INDEX row, an
INDEX link is broken, a skill's name differs from its folder, or a skill points to a missing file.
The README's "Indexed, not dumped" constraint says to run it. Passes on the current tree, catches
all five failure cases on a throwaway copy, and is clean under `shellcheck`. Nothing runs it
automatically. Decision logged.
*Superseded 2026-12-12:* the script is removed.

## 2026-12-11 (later) — Align before you build

Third gap. `workflow.md` gains "Align before you build": for large or unclear work, ask in rounds
of the questions that can be asked now, each with a recommended answer. The agent finds facts
itself, and the operator makes the decisions. Small or clear work keeps the conduct default.

## 2026-12-11 (later) — No conversation residue in committed text

Second gap. The changelog rule in `workflow.md` (Commits) was widened, not joined by a new rule.
It covers docs as well as code, and it keeps residue of the conversation ("as discussed",
"verified live") out of all committed text. The staging check in `self-review.md` points to it.

## 2026-12-11 (later) — Self-review: fixes are new work

First of four gaps found in a colleague's skill pack, written in the steer's own words.
`self-review.md` now says that fixes from a review get a pass of their own, repeated until a pass
on the current state is clean. The report says which state it covered.

## 2026-12-11 (later) — Plain technical English

At the operator's request, after a look at a colleague's skill pack: `ways-of-working/writing.md`
holds plain technical English based on ASD-STE100, in new words. The pointer skill
`technical-english` links to it, and `collaboration.md` holds the core for replies. The checker
and a rewrite of the older files are in `backlog.md`. Decision logged.
**Not yet verified:** the skill is not linked into any tool yet.

## 2026-12-11 (later) — Find a lesson's cause before recording it

From the operator's idea, checked against the decisions and layers, drafted and approved:
`memory-discipline.md` gains "Before recording a lesson, find its cause" (five causes, amend
before adding, counter-example first) ahead of the project-or-operator test. A misfiring memory
now counts as stale; the format asks for where a rule stops applying. The duplicate "wrong memory"
paragraph under *Redaction* merged into the format bullet. New pointer skill `record-lesson`;
the INDEX hook and self-review's self-critique link to the section. Periodic audit deferred to
`backlog.md`. Decision logged.
**Not yet verified:** the skill is linked into Claude Code's personal skills folder, not yet
into Kiro. Whether it fires on its own before a memory write is unconfirmed in both.

## 2026-12-11 — Log repairs

`decisions.md`: the 2026-07-20 heading was lost when the 2026-09-17 entry was inserted above it,
so that decision read as part of 2026-09-17. Heading restored and entries back in date order; no
decision text changed. Stale entries below are marked superseded.

## 2026-12-03 (later) — `local/` on first need

At the operator's correction: `local/` is created the first time a project has something to keep
uncommitted, not at adoption. Both adoption guides drop the line; the steer drops its own
`.gitignore`. The decision carries a same-day revision.

## 2026-12-03 — Security threat review and the `local/` layer

From the operator's draft (a raw patch), reworked with them: the security threat review is a
periodic full scan, its outputs go to the new gitignored `<agent dir>/local/`, it writes HTML plus
`findings.json`, its self-check points to `self-review.md`, and it is renamed to match its skill.
`knowledge-layers.md` gains the Local purpose with a fixed home; both adoption guides add the
ignore line; the INDEX hooks and `self-review.md` point to the new file. Both skills now name
their file as `agent-steer/<path>` instead of walking `../../` from their real path. Three
decisions logged. The review's method (STRIDE, axes) is kept as drafted: the operator weighed
an attacker-goals step and a money and abuse impact class, and judged them vaguer and more
confining than the draft.
**Not yet verified:** the skill hasn't been linked and run on a real target. The first real run
confirms the `check-ignore` step and the JSON's round trip on a re-run.
*Partly superseded 2026-12-11:* linked into Claude Code's personal skills folder on 2026-12-07.
The run on a real target is still unconfirmed.
*Superseded 2026-12-12:* the operator has run the skill on several repositories, and it works well.

## 2026-11-27 (later) — `skills/full-review`, installed on boot

At the operator's request, the steer gains `skills/` (Agent Skills format), starting with
`full-review`, a pointer to `self-review.md`. The INDEX has a boot step to link it into the tool's
personal skills folder, asking the operator once. Verified in Claude Code: linked into
`~/.claude/skills`, discovered without a restart, and the real-path step is needed (text-based
path resolution through the link points to a path that doesn't exist). Kiro and VS Code Copilot
get confirmed on their first boot. The decision is logged.
*Superseded 2026-12-03:* the real-path step is gone. Skills now name their file as
`agent-steer/<path>` (see `decisions.md`, 2026-12-03).

## 2026-11-27 — Self-review: four passes, run before "done"

At the operator's request, the four-way review they run by hand (checks, counter-checks, devil's
advocate, self-critique) is now the shape of `self-review.md`. Its trigger is "before calling
non-trivial work done", not just before a commit. The spine's *verify before claiming done* now
points to it, and the INDEX hook and `workflow.md` cross-link match. The decision is logged
(revises 2026-09-17). The pointer skill is on hold.
*Superseded 2026-11-27 (later):* the pointer skill shipped as `skills/full-review`.

## 2026-11-01 — Mutation pass and dependency age promoted

Two practices that recurred in adopting projects after the 2026-09-17 promotion:

- **`self-review.md`:** a new *Mutation pass* section. For security and state rules, remove each
  protection and confirm a test goes red. A mutant that doesn't compile isn't caught. A survivor is
  either a test gap or a dead check to delete. Two projects adopted it independently.
- **`self-review.md` questions:** checked against the operator's stated intent ("be critical of
  its own code, verify the bigger picture, security issues, catch short-sighted decisions and
  redundant code before each commit"). Three questions were added: bigger picture/scope first;
  security as an active hunt, folded into the exposure question; redundancy. The future-assumption
  question is named *short-sighted* so it matches how the operator thinks of it.
- **`spine/principles.md`:** dependencies are inputs. Pin releases at least two weeks old, and read
  what an update changed. Two projects use it, one deferring it to pre-production.

- **`boot-contract.md`:** a resume after context compaction counts as a session start, so re-run
  the boot. Thin evidence: one project, plus a resume in a second one where the boot didn't re-run
  until the operator asked. Promoted anyway because the fix is one clause and needs no duplication:
  the thin `CLAUDE.md` pointer already survives compaction. What was missing was the trigger.

**Considered, not promoted this round (operator's call):**
- prove the run (skip counts, compiled-out code);
- scope-creep and real-mechanism checks. Scope is partly covered now by the bigger-picture question.

Both came from one project; they stay project-local until they recur.

Also redacted a project name from the 2026-09-17 heading (no project names in the steer).

---

## 2026-09-17 — Cross-project practices promoted; public-doc redaction rule extended

Cross-project practices from another repo's sessions were promoted into the steer. Several had
independently recurred (a phased "demonstrable slice" build and an ADR↔decisions pointer showed up in
a second project too), which is the steer's own promotion signal — earned, not guessed.

- **New** [`ways-of-working/self-review.md`](../ways-of-working/self-review.md), indexed on-relevance:
  the reviewer-perspective pass (*where is it wrong*, not *does it work*), verify-assumptions-by-reading-source,
  verify-inputs-not-just-syntax, and the staging/push/CI checks outside the diff.
- **`workflow.md`:** added "one path e2e before adding layers" and the three-condition sub-agent gate;
  self-review cross-link in the Verify step.
- **`knowledge-layers.md`:** "one home per fact, everything else a pointer" + "live docs hold live work,
  not history."
- **`collaboration.md`:** defend a sound proposal through a challenge rather than fold; explain-as-you-build
  when the operator is learning the stack.
- **`memory-discipline.md`:** wrong memory is worse than none — fix/delete stale in the turn noticed; plus
  (earlier this session) extended the redaction rule so a *project's* committed public agent docs carry only
  operate/agreements/context, not operator identity. See `decisions.md` for what was deliberately **not**
  promoted (defect-clustering) and why.

**Branch state:** all of the above is on branch `steer-boot-gate-and-self-context` (3 commits ahead:
`d7d4a25` redaction, `e742092` self-review, `02b2635` sharpenings), pushed to both remotes,
**not merged**. Next step is an MR to land it — that's when the promotions go live for adopting projects.
*Superseded 2026-10-11:* merged to `main` in `9a0f659`.

## 2026-07-20 — Boot-cost finding resolved; INDEX gated; self-referential `.agents/` added

- **Resolved** the boot-cost concern from live testing. Measured the always-on layer at ~3k tokens; concluded the spine cost is worth accepting and the real waste was over-reading the on-relevance layers. Full rationale in `decisions.md`.
- **Changed** `INDEX.md`: replaced the soft "load spine always, pull the rest on relevance" prose with a hard boot directive — read only INDEX + `spine/` at boot; nothing else until a hook fires. This is the whole fix (option A). ~2 lines.
- **Added** this `.agents/` directory so the steer tracks its own context/decisions/backlog/live-state instead of leaving findings in device-local memory. Closes the "steer has no self-referential home" gap.
- **Deferred** the two-tier spine split to `backlog.md` (YAGNI until a gated boot still measures heavy).
- **Next:** the agent-steer blog post can ship — the INDEX change makes its "small always-on spine" claim honest. Remaining for the post is the operator's call (alt-text, flip `draft=false`, commit/push). The device-local `agent-steer-boot-cost.md` memory is now superseded by this dir and can be trimmed to a pointer.
