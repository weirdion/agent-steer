# Decisions

Settled choices about the steer itself, with date and rationale. Append-only — a decision stands unless a later dated entry deliberately revisits it. Records *why this and not that*.

---

## 2026-07-20 — Accept the always-on spine cost; gate the rest; defer any spine restructure

**Decision:** Keep paying the ~3k-token always-on spine cost as-is. Do **not** trim or restructure the spine to save boot tokens. Instead, harden the INDEX so on-relevance layers are *not read at boot* — make the frugal path the default, not a choice the agent can skim past.

**Context / the finding:** Live testing surfaced that reading the steer on boot spent more context than expected, and the concern sharpened into a real question: is the boot cost worth accepting, or worth optimizing? Measurement settled it.

- Always-on layer (INDEX + `spine/`) ≈ 173 lines / ~2,255 words / ~3k tokens.
- The whole repo ≈ 618 lines / ~10k words / ~13k tokens if read entirely.
- What the live test felt was not the 3k spine — it was the agent over-reading toward the full ~13k, pulling `ways-of-working/`, `adoption/`, `exemplars.md` that the task didn't need.

**Why accept the spine:** the spine buys senior-engineer *behavior from turn one* — verify before done, no sycophancy, ask before changing the requirement, security-as-default. The failure modes it prevents (a false "done," a silently-swapped requirement, a re-litigated decision) each cost far more than 3k tokens. It's cheap insurance, and its value is highest exactly at boot. Optimizing it is optimizing the wrong line item.

**Why gate the rest, not shrink it:** on-relevance content has *zero* value at boot — its right boot cost is zero, achieved by not reading it, not by making it smaller. The INDEX already promised load-on-relevance; the agent broke the promise because the instruction read as skimmable prose. The fix is a hard boot directive, not a redesign. ~2 lines changed.

**Why defer the two-tier spine split:** splitting each spine file into terse always-on rules + on-relevance rationale was the tempting optimization. Rejected preemptively as a YAGNI violation against the steer's own principles: it optimizes a cost already judged worth paying. It stays a logged option (see `backlog.md`) — revisit **only if** a *gated* spine-only boot still measures heavy in real use. Don't rebuild what isn't heavy.

**Bonus:** the INDEX gate makes the agent-steer blog post's claim ("load the small always-on spine") honest before it ships.

**The framing that resolved it:** accept vs. optimize is not one decision — it's per-layer. Pay for behavior always (always needed); pay for on-relevance content never, until its hook fires. What the test measured wasn't the cost of the design — it was the cost of the design not being followed, which is a far cheaper problem than a redesign.
*See 2026-12-11:* the preferences now load at boot with the spine. The spine itself is unchanged.

## 2026-09-17 — Which cross-project practices to promote, and what to leave out

**Decision:** Promote a set of practices surfaced from another project's sessions (offered as candidates
for the steer), each stripped to its generalizable rule with the originating project's specifics removed.
Self-review became its **own** on-relevance file rather than a section of `verification.md`; the rest
attached to existing files (workflow, knowledge-layers, collaboration, memory-discipline).

**Why these:** each was a practice that had already earned its cost in real work, and two of them had
independently recurred in a second project — the steer's stated bar for promotion (recurrence across
projects = genuine invariant, not a guess; see `ways-of-working/knowledge-layers.md`).

**Why self-review as its own file:** `verification.md` answers *does it work* (verify by running, the
can't-verify case). The self-review pass answers a different question — *where is it wrong* — and is a
distinct discipline (adversarial perspective shift + blast-radius checks outside the diff) substantial
enough that folding it in would blur verification's focus. Loaded on relevance, not always-on: it applies
before a commit/push, not every turn.

**What was deliberately NOT promoted:**
- **Defect-clustering heuristic** ("bugs cluster in protocol/glue code"). Kept as a one-line *calibration*
  inside self-review, but **not** elevated to a steer rule — it's an empirical observation from one
  codebase, not a durable invariant, and the steer stays principle-level. If wanted as reviewer
  calibration it belongs in device memory, not the public steer.
- **Memory-placement restructure.** The candidate largely duplicated existing `memory-discipline.md`
  content (device-local vs repo-tracked, the project-or-operator test). Added **one** new crisp line
  (wrong memory worse than none) rather than restructuring a layer split that already works.

**The framing:** promotion is subtractive, not additive — the value is in what earns a place at the right
altitude, and saying no to the rest is what keeps the steer from bloating into a project's changelog.
*Revised by 2026-11-27:* self-review runs before calling work done, not only before a commit.

## 2026-11-27 — Self-review runs before "done", in four passes (revises 2026-09-17)

**Decision:** Self-review's trigger moves from "before a commit or push" to "before calling
non-trivial work done", and that work includes plans, decisions and recommendations as well as
code. The file is organized as four passes: checks (the existing questions), counter-checks
(confirm each claim by a different route; the input check and the mutation pass move under it),
devil's advocate (attack the premise and argue for the rejected option), and self-critique (review
how the work was done, against the conduct rules). Depth scales with the blast radius. A
one-clause pointer from the spine's *verify before claiming done* makes the trigger reachable
without loading the file at boot. The file stays on-relevance; the 2026-09-17 decision otherwise
stands.

**Why:** the operator runs exactly this four-way review by hand, across projects, before accepting
work as done. Writing it into the steer makes it the default rather than a prompt they have to
type. The commit-only trigger missed the work behind some of the costliest mistakes: plans and
recommendations built on a premise nobody checked, which no diff review can catch.

**Not done (operator's call):** a thin skill that points to this file, for an explicit command.
On hold; the trigger in the steer comes first.

## 2026-11-27 — Skills live in the steer and install themselves on boot

**Decision:** The steer gains `skills/`, holding thin pointers in the open Agent Skills format
(`SKILL.md`). The first is `full-review`, which points to `self-review.md` and means the same as
the operator saying "full review". Each skill only points; its content stays in the steer. On
boot, an agent in a tool that supports personal skills checks that each one is linked into its
personal skills folder, asks the operator once if not, and links it, never copies. A skill
resolves its own real path before reading relative to it.

**Why:** the operator works in several tools (Claude Code, Kiro IDE and CLI, VS Code Copilot),
each pointed at a local clone of the steer, and the agents adapt to their tool on first boot.
The skill follows the same pattern: one source, set up by whichever agent boots, with no
per-tool list to maintain elsewhere. All three tools read `SKILL.md`. Links keep each install
tracking the steer, where a copy would drift. Asking once keeps boot from writing outside the
project silently. The real-path rule is there because tools that resolve paths as text
(tested: Node `path.resolve`, Python `normpath`) turn `../../` from the link's location into a
path that doesn't exist.

**Rejected:** linking skills from dotfiles. It works only where dotfiles is installed, and it
needs a line for every tool's skills folder.
*Revised by 2026-12-03:* skills name the steer file from the agent-steer root. The real-path step is gone.


## 2026-12-03 — A fixed, gitignored `local/` for what must never be committed

**Decision:** Knowledge layers gain a seventh purpose, **Local**, and unlike the others it has a
fixed home: `<agent dir>/local/`, listed in the root `.gitignore`. It holds material an agent keeps
on its device but must never commit: security findings, live-state snapshots, raw logs, scratch.
An agent proves the path is ignored (`git check-ignore`) before writing to it. Only judgments safe
to commit leave it. Both adoption guides add the ignore line; the steer's own `.gitignore` has it.

**Why:** the operator raised it while shaping the security threat review, whose output lists a
system's weaknesses. Every other purpose is left to the project's layout, but this one is a safety
rule: a predictable path lets agents, skills and ignore rules agree, and lets the rule be checked.
Two users already exist (a portfolio repo's device-local folder for leak-sensitive material, and
the threat review), which meets the bar for a structural rule.

**Revised 2026-12-03, same day:** `local/` is created on first need, not at adoption. The
operator pointed out that most projects never have anything uncommitted to keep, and adding the
folder everywhere is the empty ceremony the adoption guides warn against. The fixed name stands;
the adoption guides no longer add it, and the steer drops its own `.gitignore` until it needs one.

**Rejected:** a `.gitignore` inside `local/` containing `*`. It needs no root edit, but it is
invisible in review and is lost if the folder is deleted; the root line is the one people see.

## 2026-12-03 — Security threat review: a periodic full scan, separate from self-review

**Decision:** The steer gains `ways-of-working/security-threat-review.md` and a pointer skill,
`security-threat-review`, from the operator's draft. It is a periodic full scan (before first
production, on an architecture change, on a slow schedule, or when asked), not a per-change check;
`self-review.md` stays the per-task review and points to it. Its self-check step runs
self-review's four passes instead of restating them. Output is an HTML report and `findings.json`
(JSON, not CSV: list-valued fields, multi-line text, and the next run reads it back) in
`<agent dir>/local/security-threat-review/`. Stable finding IDs carry across runs on that device.

**Why:** running a full threat model on every change costs far more than it finds. A default
output folder at the repository root sat one `git add .` away from committing a list of
weaknesses. The draft's file name was renamed to match the skill, because Claude Code ships a
built-in `/security-review` that reviews a branch's changes.

## 2026-12-03 — Skills name steer files from the agent-steer root (revises 2026-11-27)

**Decision:** A skill names the file it points to as `agent-steer/<path from the root>`, and the
agent finds the clone the way it does at boot. Skills no longer resolve their own real path and
walk `../../` from it.

**Why:** the operator asked for the simple form. The `../../` walk broke if a skill moved or
nested deeper, and a copied skill had no steer above it at all. The 2026-11-27 rule tried to
make that walk reliable; now there is nothing left to resolve. Every agent already knows where
its steer clone is, because boot reads it first.

## 2026-12-11 — Find a lesson's cause before recording it

**Decision:** `memory-discipline.md` gains a step before the project-or-operator test: name what
caused a mistake (a slip, missing project knowledge, an operator preference, miscalibrated
guidance, or a one-time call), and record only what that cause calls for, which is often nothing.
A rule that is earned is amended into an existing one where one covers the area, and tested
against a counter-example first, with its limit written in. A memory that misfires is narrowed or
deleted, not only one that is contradicted. A thin skill, `record-lesson`, points to it, and the
self-review's self-critique and the INDEX hook link to it. A periodic memory audit is deferred to
`backlog.md`.

**Why:** the operator raised it: lessons pile up as rules, nothing weighs a rule against the cases
it later misfires on, and agents follow a rule's wording rather than its reason. Pruning only on
contradiction left over-broad rules standing. The steer already holds its own promotions to this
bar (2026-09-17: promotion is subtractive; the defect-clustering heuristic was left out as one
codebase's observation); this applies the same test to every lesson. No misfiring memory is on
record yet, so the section stays short and the audit waits for evidence.

**Why a skill:** tools write memories and rules through their own flow, which doesn't read the
INDEX, so the hook alone is passive. Claude Code and Kiro both load a skill when its description
matches the task, which makes it the one trigger that works in both. Tool-level hooks (a Claude
Code `PreToolUse` reminder on memory writes; a Kiro hook or file-matched steering on rule edits)
are left optional, for a tool where the skill proves skimmed.

**Rejected:** a separate "lessons" file or a restructure of `memory-discipline.md`. The
2026-09-17 decision turned down restructuring a layer split that works, and two of the five
causes route through rules the file already has.

**Evidence:** the operator's practice, ratified. No misfiring memory on record yet.

## 2026-12-11 — Plain technical English, based on ASD-STE100

**Decision:** The steer gains `ways-of-working/writing.md` and a pointer skill,
`technical-english`. The rules are the sentence rules of ASD-STE100 in full, with the vocabulary
only as far as it sounds natural. They also cover how to rewrite without losing a fact or changing
its strength. They apply to replies, files and agent instructions. The core for replies sits in
`preferences/collaboration.md`, because that file loads on any interaction. A checker script and
a rewrite of the older steer files are deferred to `backlog.md`.

**Why:** the operator wants it as the default. The steer's lean rules remove ceremony but say
nothing about how a sentence is built. Agent instructions are read by agents that act on the
words, and a rewrite that changes a rule's strength changes every project's behavior. The idea
came from a colleague's skill pack. The text here is new, and ASD-STE100 is credited as the
source.

**Not in the spine:** it would add to the boot cost that the 2026-07-20 decision accepted as it
is. `collaboration.md` already loads on every interaction.

**Rejected:** a diagram in every file for review (a diagram only where the subject has parts,
steps or states), HTML pages, and the trademark in the skill's name.

**Evidence:** the operator's preference, ratified. ASD-STE100 has decades of use in technical manuals. Its effect on agent text is untested here.
*Corrected 2026-12-12:* the sentence rules apply with the exceptions that `writing.md` states, not in full.

## 2026-12-11 — The steer's first script: an INDEX consistency check

**Decision:** `scripts/check-index.sh`, in POSIX `sh` with no dependencies, checks that the INDEX
and the files agree: every guidance file and skill has a row, every INDEX link resolves, every
skill's name matches its folder, and every file that a skill points to exists. The README's
"Indexed, not dumped" constraint says to run it after a file or a skill is added, renamed or
removed. Nothing runs it automatically.

**Why:** the INDEX is how an agent finds guidance, and a file with no row is invisible to it. Each
new file and skill adds rows by hand, and a reading check misses a dropped row easily. A
colleague's skill pack keeps the same kind of check for its catalog, which suggested it.

**Why a script here, when skills hold no code:** it checks the steer itself and is not guidance
for projects, so the rule that skills are pointers does not apply. It lives at the root in
`scripts/`, not in a skill.

**Rejected:** a CI job or a commit hook. The steer has no CI, and a hook would have to be set up
on each clone. Add one if the check is skipped in practice.

**Evidence:** a tool, not a rule. It catches the five failure cases tested on a copy.
*Reversed by 2026-12-12:* the script is removed.

## 2026-12-11 — Preferences load at boot; INDEX hooks hold only the trigger

**Decision:** The boot set is the INDEX, the spine and `preferences/collaboration.md`. Each INDEX
hook names when to load a file, not what the file says. The README, the boot contract and the
new-project guide say the same.

**Why:** the preferences hook was "any interaction", so the file loaded on every session while the
boot rule said that it did not. The 2026-07-20 measurement left it out, and the reply rules for
plain technical English depended on an agent reading the hook loosely. Hooks had grown into
summaries (up to 66 words), which cost every boot and blurred the trigger that the gate matches
on. Boot is now 3,336 words, against 3,568 read in practice before the change. The 2026-07-20
decision stands: the spine is unchanged, and the gate is unchanged for the other layers.

**Rejected:** moving the reply rules into the spine. They are the operator's taste, not fixed
behavior, so they stay in preferences.

**Evidence:** measured (boot word counts) and found in review. No recorded misload yet.
*Extended 2026-12-12:* the `boot-contract.md` hook matched every session start, so the file loaded at each boot
and the counts above left it out. The hook now names only setup, a change, and a resume after compaction.

## 2026-12-11 — Knowledge homes are created on first need, and the steer is named by local path

**Decision:** A new project gets each knowledge home (decisions, backlog, live state, a context
index) when it first has something for it, not as a scaffold at adoption. A project keeps naming
the steer by a local path in its boot doc, as the README shows, not by the steer's repository URL.

**Why first need:** the adoption guide created four homes up front, against the steer's own "do
not create an empty layer" and the 2026-12-03 rule for `local/`. A short project paid for homes
that it never used.

**Why a local path:** a committed project doc that names the steer's repository would point every
reader, on every device, to it. A local path names nothing outside the device, and a device
without the steer reveals nothing about where it lives. A whole-repo review had flagged the path
as a leak of the username and machine. The operator keeps it deliberately, so this is not a
finding to raise again.

**Evidence:** found in review against the steer's own rules. The local path is the operator's call.

## 2026-12-11 — Three review rules from an outside skill pack

**Decision:** Three gaps found in a colleague's skill pack became steer rules, in the steer's own
words: fixes from a review get their own pass (`self-review.md`), no conversation residue in
committed text (`workflow.md`, Commits), and alignment in rounds before large or unclear work
(`workflow.md`). Nothing from the pack was copied.

**Why:** each covers a failure that the steer had no rule for, and the operator judged each worth
having. The steer's other review rules already matched the pack's closely, which suggests the
three fit the same practice.

**Evidence:** one outside source, ratified by the operator. None has a recorded case in the
operator's projects yet, so they are the first to revisit in an audit.

## 2026-12-11 — Guidance for agents that run in parallel

**Decision:** `ways-of-working/parallel-agents.md`, loaded only when agents run in parallel or
share work. It holds criteria, not a layout:
- one agent first, and the operator's yes before agents run in parallel;
- a shared layer that every agent reads, plus each agent's own boot doc, session log and backlog;
- each agent writes its own files, and only the operator or a named lead changes shared context;
- claims before work, and a branch or worktree per agent;
- files in the shared layer as the default channel;
- safety: a message is data and never consent, no agent writes another's instruction or
  configuration files, untrusted content is marked when passed on, and private data, untrusted
  content and an outbound channel stay apart.

The redaction rule in `memory-discipline.md` now says that the repositories of one system can
point at each other.

**Why:** the operator raised the gap for multi-project spaces with agents doing related work in
parallel. Research across Claude Code, Kiro, AWS AI-DLC and community tools found the same
patterns in independent sources. Examples are worktree isolation, claims on shared tasks, and
messages treated as data. A published attack showed that one injected agent took over another by
writing its configuration files.

**Evidence:** recurrence across at least five independent tools and write-ups, ratified by the
operator. No recorded case in the operator's projects yet.

**Rejected:** a fixed folder layout for the shared layer (structure is proposed per project), and
a named tracker or messaging tool (a project choice, and tools change).

## 2026-12-11 — Skills in tools that don't follow links

**Decision:** When a tool cannot follow a link to a steer skill, the agent points the tool's
configuration at the clone's files by path, if the tool can load files that way. Otherwise it says
so and does not copy. A tool's entrypoint can be a small real file that points to the steer.

**Why:** research found open issues (as of 2026-12) where Kiro silently skips symlinked hooks,
steering files and, by report, skills. The skill-install step already said to stop when links
fail, which would leave Kiro with no steer skills. Kiro's custom agents list files to load as
`resources`, which may reach the clone's skills without a link.

**Evidence:** the Kiro issues are open on GitHub. Whether a `resources` path loads a skill is
unverified, and the first Kiro boot confirms it. Fallback, the operator's call: no steer skills in
Kiro until links work.

**Rejected:** a copy with a drift check. It reverses "never copy", and a check that is not run
lets the copy drift anyway.

## 2026-12-12 — Hard checks for rules that must never break

**Decision:** `boot-contract.md` says that a rule which must never break also gets a hook or a
permission rule in the tool, set up per project or per device. The steer states the rule and holds
no hook itself.

**Why:** an instruction file guides an agent but does not stop it. For a secret in a commit or a
destructive command, one miss is already the incident.

**Evidence:** found in review, and supported by the tools' own docs. No recorded case in the operator's
projects yet. The rule was added on 2026-12-11 without an entry.

## 2026-12-12 — Remove the INDEX check script (reverses 2026-12-11)

**Decision:** `scripts/check-index.sh` is removed. The README asks for a reading check of the INDEX
after a file or a skill is added, renamed or removed.

**Why:** the operator questioned whether it was needed. The INDEX is short enough to read in full,
and nothing ran the script. It also passed when the row of a file that a skill points to was missing,
because the link in the skills table counted as the row. A check that wrongly says "ok" is worse
than none.

**Rejected:** fixing it. That means maintaining a parser for a file of about 20 rows.

**Evidence:** tested on copies. It missed four of six dropped rows.

## 2026-12-26 — Ask before an action leaves the project

**Decision:** `spine/conduct.md` has a rule to ask before an action reaches outside the project:
running a tool, changing a file or calling a service. A task covers the steps it plainly needs. A
script is read before its first run. `boot-contract.md` adds that a sandbox is a stronger hard check
than a rule that matches command names.

**Why:** the operator approves what they can see. The steer is tool-agnostic, so it cannot rely on
one tool's own prompts.

**Rejected:** the proposal's longer version. "Work freely inside the project" conflicts with the
other spine rules. The list of what counts as outside invited too many requests. A separate
`ways-of-working/` file would never load at the right moment, because the rule applies on every turn.

**Evidence:** thin. Two cases in one session, by one agent in another project, written up as a brief.
The agent ran an uninstall script with `-h` without reading it, and the script removed the
operator's shell setup. While repairing it, the agent ran a system backup tool from a script, which
showed the operator an unexplained prompt for a network volume. The rule is adopted because asking
costs one line and a hidden effect can cost the operator's setup. The sandbox finding was tested
with one tool, and whether a sandbox would have stopped the second case was not tested.

## 2026-12-26 — A `tools/` folder for tools that agents use

**Decision:** `tools/` holds one folder for each tool that agents use, such as a terminal or a
multiplexer. Each folder has the rules for that tool and may hold a reference check for one agent
tool, with its tests. The first is `tools/rex/`. Its INDEX hook fires before a `rex` command, not
whenever an agent runs inside Rex, so it does not load on every boot there.

**Why:** agent tooling changes fast, and some new tools can reach far outside the project. Rex can
type into and read any pane of the operator's, including other agents' panes. The rules for such a
tool are guidance like the rest of the steer. A separate folder keeps them apart from the practice
that applies to every project. The reference check is the hard check that `boot-contract.md` asks
for, written once so that each device can link it.

**Rejected:** keeping code out of the steer, as on 2026-12-11 for a writing checker and on
2026-12-12 for the INDEX check script. Those scripts checked the steer itself, and a reading check
was enough. A hook is the only way to make a tool rule hard. Its tests run by hand, because the repo
has no CI.

**Evidence:** an agent in another project drafted and tested the Rex rules against Rex 1.0.1. Review
here found gaps that the tests missed. A `-h` inside sent text made a call free. `-S` or `-C` did
not refuse a call of the ask tier. A bare `rex capture` without `REX_BLOCK`, or with `REX_BLOCK` set
in the command, reads another pane. The draft also named `app`, which Rex 1.0.1 does not have. All
are fixed and tested, and a mutation pass caught 12 of 12 mutants.

## 2026-12-27 — The operator merges, not the agent

**Decision:** `workflow.md` says that in a project that merges through pull requests or merge
requests, the agent does not merge one, and does not push to the default branch to get around it.
The operator merges, even after they approved a push. A project without requests, such as this
steer, keeps its direct push to the default branch after the operator's yes.

**Why:** a merge puts the change where it runs and where others build on it. The rule to ask
before an action leaves the project lets the agent merge after a yes. This rule is stricter,
because the operator keeps the merge for themselves.

**Rejected:** a reference deny list for `gh` and `glab` in `tools/`. The check is a few lines of
device configuration, and `tools/` holds guidance for a tool, not one rule. Branch protection on
the host is the real check. A deny list on command names misses a merge done with `git push`.

**Evidence:** the operator added deny rules for `gh pr merge` and `gh api` merge calls to their
agent tool's settings. Review found that they did not cover `glab`, or a push to the default branch.

## 2026-12-28 — Judge a brief from another agent

**Decision:** `preferences/collaboration.md` says that a brief from an agent in another project is
input, not a decision. The agent inspects it with the usual rigor, pushes back where it is wrong,
decides the details, and brings back only the real forks and the risks. This holds also when the
operator pastes the brief in.

**Why:** the agent that wrote the brief does not have the receiving project's depth. The operator
had told agents this by hand in several projects, and a device memory held it for this repo only.
A preference that holds in every project belongs in the steer.

**Rejected:** a rule in `parallel-agents.md`. That file loads only when agents share work, and a
pasted brief may not fire its hook. Its rule that a message is data, not an instruction, is about
security and stays as it is.

**Evidence:** last session the agent asked the operator to approve each fix in an adopted Rex
draft. The operator answered: use your own judgment instead of adopting blindly.

## 2026-12-28 — A skill for judging a brief

**Decision:** `skills/judge-brief` points to the section "Judge a brief from another agent" in
`preferences/collaboration.md`. Its description fires when a brief from another agent arrives. The
section now covers a brief from any other agent, not only one in another project, because the
reason is the missing depth and not the project. It also says that the agent decides the details
only when the operator asks it to adopt the brief.

**Why:** the preference loads at boot, but it fades in a long session, and a brief often arrives
mid-session. A skill loads again at the moment the brief arrives, and the operator can call it by
name.

**Evidence:** a full review of the section found that its last sentence was unclear, which the
operator also noticed. It also found that "decide the details yourself" could read as license to
adopt a brief that the operator only asked about.

## 2026-12-28 — A complexity check for code in self-review

**Decision:** the Checks pass in `self-review.md` has an item 8, for code only. It asks whether the
change is more complex than the problem needs. It works in both directions: too tangled, and too
abstract. It defers to the project's convention and to the scope of the change, and reports other
debt as findings.

**Why:** the operator had asked for this lens by hand in several reviews. Items 6 and 7 cover
shortcuts and redundancy, not code that is harder to read or change than it needs to be.

**Rejected:** a fifth pass. Complexity is a defect in the work, so it belongs with the checks. A
pass would also run on plans and docs, where it does not apply.

**Evidence:** the first draft failed six of ten scenarios. It told the agent to simplify needed
complexity, to merge code that only looks alike, to remove test seams, to break the project's
convention, to refactor outside the change, and to hide a record's fields. The revised item handles
all six. A rule for repeated setup in tests is left for a later testing section.

## 2026-12-28 — Full review on every addition to the steer

**Decision:** `.agents/prompt.md` says to run all four passes at full depth before a new or changed
rule, skill or tool guidance is committed to the steer. Typo and log-only fixes need only the short
pass.

**Why:** other projects build on the steer, so a weak rule spreads. `self-review.md` already asks
for all four passes on work that others build on. The local line removes the judgment call for
this repo.

**Evidence:** today the full review found real problems in each of the last two additions: two
wording faults and an overreach in the brief rule, and six failed scenarios in the complexity check.
