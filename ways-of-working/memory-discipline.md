# Memory Discipline

Memory is the narrowest knowledge layer and the easiest to abuse. Kept disciplined, it's the agent's record of *how to work with this operator and this project* that no doc captures. Left loose, it becomes a second, stale copy of the docs.

## What memory is for

Memory holds **behavior-shaping context that is not documented elsewhere**:

- A correction: the operator said "not that, do this" — save what to avoid, and the reason.
- A confirmed non-obvious choice: "yes, that was right" — save it so future sessions don't drift away from a validated approach.
- A working-agreement rule or preference the operator stated.
- A lesson from an incident: a mistake that cost a cycle, so it isn't repeated.

A correction and a lesson both come from a mistake: find the mistake's cause before recording either (see [below](#before-recording-a-lesson-find-its-cause)).

## What memory is NOT for

- **Facts already in the docs.** What the project is, its architecture, current work, decisions — those live in their layers (see [knowledge-layers.md](knowledge-layers.md)). Update the doc, not memory.
- **Task-in-flight state.** That's live state, not memory.
- **Anything derivable from the code or the history.** If `git log` or the source already says it, don't restate it.

*Why the hard line:* memory that duplicates docs goes stale independently, and then two sources disagree. A wrong memory is worse than no memory — it actively misleads. Keep memory to the things that have no other home.

## Format and index

- One fact per file, with frontmatter (a slug, a one-line description used to judge relevance, a type).
- The body states the rule, then a *why*, a *how to apply*, and where it stops applying, so a future session can judge edge cases rather than pattern-match.
- Index each entry with one line and a *when to load* hook. Scan the index on start; load an entry only when its hook matches. Never put memory content in the index — it's a pointer.
- **Correct or delete stale memory the moment you notice it.** A memory that contradicts current code or a newer decision, or one that fired on a case it wasn't meant for, gets fixed in the same turn, not "later". A stale entry is trusted and false, and the layer stays worth reading only if its entries can be trusted on sight.

## Before recording a lesson, find its cause

A mistake or a correction invites a new rule, and most shouldn't become one. Rules pile up, nothing weighs a new one against the cases it later misfires on, and an agent follows a rule's wording long after its reason stopped applying. Before writing anything, name what caused the mistake. The cause decides where the lesson goes, and often that's nowhere.

| Cause | Record |
|---|---|
| **A slip**: existing guidance covered it and wasn't followed. | Nothing new. If the same slip recurs, the guidance isn't being found or isn't clear: fix its hook or wording rather than adding a rule beside it. |
| **Missing project knowledge**: a fact about this project no doc held. | The doc that owns that fact (see [knowledge-layers.md](knowledge-layers.md)). Memory only if it has no other home. |
| **An operator preference**: how the operator works, true in any project. | A candidate for the steer's preferences: the [project-or-operator test](#the-project-or-operator-test--and-promotion-to-the-steer) below. |
| **Miscalibrated guidance**: a rule, skill or runbook was followed and was the wrong call (too strict, too lenient, or written from one point of view). | Re-examine that guidance from the side it missed, and amend it. If it's the steer's, propose the change to the operator. A memory that misfired is narrowed or deleted. |
| **A one-time call**: a judgment that depended on this situation. | Nothing. |

This is for lessons from mistakes and corrections. A confirmed non-obvious choice is still recorded as it is.

When the cause does call for a rule:

- **Amend before adding.** Find the rule that already covers this area and change it. Add one only when none does.
- **Find the counter-example first.** Name a case where the rule as drafted would have been wrong, and narrow it until that case holds. If it can't be narrowed, it was a one-time call. Write the limit into the rule, so the next session reads where it stops applying, not just its wording.

*Why:* every rule gets applied to cases its author never saw. A lesson recorded without its cause turns one mistake into a standing instruction, and enough of them make an agent rigid exactly where judgment was needed.

## The project-or-operator test — and promotion to the steer

Before writing a memory, ask: **is this lesson about *this project*, or about *the operator*?**

- **About the project** — a gotcha specific to this stack, this repo's history, this codebase's shape. → Local memory. It belongs to this project and shouldn't leak elsewhere.
- **About the operator** — a preference or working style that would hold in *any* project ("surface options with a recommendation, then build"; "keep commit messages tight"). → This is a candidate for the steer's [preferences](../preferences/collaboration.md). Raise it: "this seems like a general preference, not project-specific — worth promoting to the steer?" On confirmation, it moves up, where every project inherits it, and it stops being re-learned per repo.

*Why the test exists:* without it, operator-level preferences get rediscovered and rewritten in each project's memory, and the steer never accumulates them. The test is the flow that lets the steer *grow* from lived experience instead of only being edited by hand — the agent gains a scar in one project, and if it's a scar about *how the operator works*, it becomes part of the practice everywhere.

## Redaction — hard rule

Memory is in git. Project memory: no secrets, no credentials, no personal detail beyond what the project already exposes. Anything promoted to the steer is **public and project-agnostic** — no project names, no stacks, no machines, no paths, no personal specifics. Guidance-level content is safe; identifying detail is not. When in doubt, state the principle without the instance.

The same line applies to a project's **committed agent docs** (its `.agents/` boot doc, decisions, logs), not just memory: in a public repo they carry only what an agent needs to *operate* — the working agreements and general project context. Operator identity, employer, motives, and pointers to the operator's other, unrelated projects are operator context, not project context (the repositories of one system can point at each other); they belong in device-local memory, not in a world-readable repo. A constraint whose *rationale* is personal (e.g. why a clean-room rule exists) is stated as the impersonal rule the agent enforces, with the personal "why" left out.
