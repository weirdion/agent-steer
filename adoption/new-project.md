# Adopting a New Project

Scaffolding a fresh repo into the practice. Because the steer carries the commons, a new project inherits almost the entire way of working by writing very little — it states only what's true about *itself*.

## The goal

Stand up a project agent directory that: points at the steer, captures what *this* project is, and gives a fresh session a clean boot. Not more. Resist the urge to pre-write rules the project hasn't earned yet — a new project has no scars, so it should have almost no OVERRIDE content. Its rules will accrete as it drifts and gets corrected.

## Steps

0. **Propose the arrangement.** Before creating anything, look at the project's shape and propose the structure — what the agent directory is called, whether one context is enough or the work splits by purpose, where agent-facing docs live, which coding tools need a thin entrypoint (see [../ways-of-working/boot-contract.md](../ways-of-working/boot-contract.md) for the criteria). For a fresh, single-purpose project this is usually trivial — one agent directory — but say what you're doing and get the operator's yes before laying down structure. Structure is proposed, not imposed.

1. **Add the steer pointer.** The first item in the project's read-first sequence points at the steer's `INDEX.md`: load the spine and the preferences, pull ways-of-working on relevance, then read the local files (which state only divergence). See [override-convention.md](override-convention.md).

2. **Write the "what and why."** A short vision/purpose: what this project is for, what it deliberately isn't (yet), what problem it solves. This is the one thing the steer can't supply — it's the project's identity.

3. **Sketch the architecture, lightly.** Even a few lines: the shape, the major pieces, the structural decisions already made. Expand as the structure firms up. Don't over-specify a design that hasn't been built.

4. **Give each kind of knowledge a home when it first arrives.** A decisions log when the first choice is settled, seeded with its *why*. A backlog when the first piece of work is deferred. A live-state log once the work spans more than one session. A context index once there is more than the "what and why" to point to. A short project may never need some of them, and that is fine. See [../ways-of-working/knowledge-layers.md](../ways-of-working/knowledge-layers.md) for what each one holds.

5. **The same holds for project-specific homes.** A needs-verification checklist when the agent first can't run the thing. A memory dir when the first behavior-shaping lesson appears, not before. Don't create empty ceremony.

6. **State the load-bearing local rules — only the real ones.** If the project has a genuine, known constraint from the start (a hard security boundary, a specific convention the operator insists on), write it as LOCAL with its *why*. If it doesn't, write nothing — the spine and ways-of-working already cover the defaults.

## What "done" looks like

A fresh session can read the steer, then the project's agent directory, and know what this is and how it's shaped. As the project grows, it also learns what's decided, what's deferred and where work stands, from homes that exist because something needed them. If that boot works, the scaffold is complete. Everything else the project earns as it grows.

*Why start thin:* a new project loaded up with inherited-looking rules it never earned is cargo cult — nobody believes rules that don't trace to a scar. Start with identity, and let the homes and the specifics accrete from real experience. The steer supplies the discipline; the project supplies the story, over time.
