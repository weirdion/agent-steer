# agent-steer

Directional guidance for coding agents. **Read it as steering — don't clone or copy it into a project.**

This repository is how a project's agent learns *how work is done here* and *how the operator likes to collaborate*, then applies that in the project's own idiom. It is a reference an agent consults, the way a new engineer reads a team's working agreements before touching the code — not a package that gets installed.

## What this is (and isn't)

- **It is** a small, indexed set of durable guidance in four layers: universal engineering + conduct principles, ways of working, collaboration preferences, and skills that point into them.
- **It is not** a template to copy, a set of files to symlink, or a per-project ruleset. Nothing here is duplicated into a project. A project *points at* this repo and reads it.
- **It is not** project-specific. Nothing here names a repo, a stack, a machine, a path, or a person. Project-specific rules are *earned by that project* and live in that project's own agent directory (whatever it's called — the steer blesses no specific name). See [Steer defines, project overrides](#steer-defines-project-overrides).

## The layers

| Layer | Changes | Loaded | Directory |
|---|---|---|---|
| **Spine** | Rarely | Always | [`spine/`](spine/) — universal engineering principles + agent conduct |
| **Ways of working** | As the practice gains scars | On relevance | [`ways-of-working/`](ways-of-working/) — how a project is structured, boot contract, knowledge layers, workflow, verification, memory |
| **Preferences** | As the operator's taste is learned | Always | [`preferences/`](preferences/) — how the operator likes to collaborate |
| **Skills** | When a practice earns a command | Linked once per tool, invoked on demand | [`skills/`](skills/) — thin `SKILL.md` pointers into the layers above; no content of their own |
| **Tools** | As agent tooling changes | On relevance | [`tools/`](tools/) — one folder per tool that agents use: its rules, and an optional reference check for one agent tool |

Read [`INDEX.md`](INDEX.md) first. It is one line per topic with a *when-this-applies* hook, so an agent loads the spine and the preferences always, and pulls the deeper layers only when they're relevant, instead of ingesting the whole repo and forgetting half of it by mid-session.

## How a project adopts this

A project opts in by naming this repo in its own boot sequence. Adoption is explicit and visible — you can tell which repos are in the practice by whether they point here.

```
# in a project's .agents/prompt.md, at the top of "Read first":
0. STEER — read <path-to>/agent-steer/INDEX.md, load the spine and preferences,
   pull ways-of-working on relevance. Then read the
   local files below, which state only what diverges from the steer.
```

To bring a project in — new or existing, in any state — follow the procedure in [`adoption/`](adoption/):

- [`adoption/new-project.md`](adoption/new-project.md) — scaffolding a fresh repo into the practice.
- [`adoption/existing-project.md`](adoption/existing-project.md) — retrofitting a repo that already has code and history.
- [`adoption/override-convention.md`](adoption/override-convention.md) — how a project's local files mark where they diverge from the steer, and why.

### Steer defines, project overrides

The steer holds the canonical ways of working. A project's local agent directory states only what is **local** (true for this project alone) or an **override** (this project deliberately diverges from the steer). Where a project is silent, the steer governs. Where a project has earned a local rule, the local rule wins **and the divergence is marked** so a reader knows it's a deliberate scar, not drift.

The consequence: a new project inherits the whole practice by writing almost nothing, and a mature project's local boot doc gets *thinner* over time as its universal parts move into the steer and only its earned, project-specific rules remain.

### Two altitudes: directive on behavior, advisory on structure

The steer speaks at two altitudes, and they are not the same:

- **Behavior is directive.** The [spine](spine/) — engineering principles and agent conduct — is non-negotiable. Verify before claiming done, no sycophancy, security as default. These hold in every project, no proposing.
- **Structure is advisory.** How a repo is *arranged* — what the agent directory is called, whether one agent context is enough or the work splits by purpose, where agent-facing docs physically live — is **derived from the repo's actual shape, proposed by the agent, and ratified by the operator.** The steer supplies the *criteria to reason with*, never the arrangement itself. Nothing structural is created or moved without the operator's yes.

An agent adopting the practice must not read "propose, don't impose" at the structural layer and soften the conduct spine. Behavior is fixed; arrangement is proposed.

## Design constraints (for anyone editing this repo)

1. **Public and project-agnostic.** Treat every file as world-readable. No repo names, no stacks, no machines, no paths, no personal detail. If a rule can't be stated without naming a project, it isn't a steer rule — it's a project rule.
2. **Indexed, not dumped.** New guidance gets a one-line `INDEX.md` entry with a *when-this-applies* hook. Guidance that can't earn a hook probably isn't load-bearing. After you add, rename or remove a file or a skill, check that its INDEX row and links still match.
3. **Rules carry their *why*.** A rule without a reason can't be applied to an edge case and can't be revised deliberately. State the reason, briefly.
4. **No invented precision.** Qualitative guidance an agent can actually judge — not fabricated metrics (complexity thresholds, health indices, decay rates) that read authoritative but measure nothing.
5. **Scars are welcome, and each says what earned it.** This repo evolves. A rule enters in one of two ways: it recurs across projects, which shows that it is universal, or the operator states it as their practice and ratifies it. Its decision entry records which way, and the evidence so far ("recurred in two projects", "operator's practice, no recorded case yet"). Thin evidence does not make a rule wrong, but it makes the rule the first to revisit. `git log` should read as the evolution of how work is done.
6. **Mind the altitude.** If a piece of guidance answers *"how is this repo arranged?"* it is probably pitched too low. Restate it as the **criteria** by which an agent proposes an arrangement, and leave the operator as the ratifier. The steer names what must exist (the layers, the invariants) and how to reason about placement — not where things go in any given repo.
7. **The correctness frame is not universal.** Most guidance here assumes work whose goal is correct software. Some work is *exploratory* — creative, experimental, research — where "done" is a captured learning and failure is expected output, not a violation. Where a rule assumes correctness-as-goal, say so, so an exploratory track can apply it in its own frame.

## Reference exemplars

Real projects that realize this practice are the best illustration of the principles — but they are **illustrations, not templates**. See [`exemplars.md`](exemplars.md). Do not copy their project-specific rules; read them to see the invariants *realized*.
