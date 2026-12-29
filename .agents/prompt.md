# Boot prompt — agent-steer

This repo is the steer itself, so the steer and the project are the same clone. Paths are
relative to the repo root.

## Read first

1. **Steer:** read `INDEX.md`. Load everything under `spine/` and `preferences/collaboration.md`.
   Load other files only when their INDEX hook fires.
2. **Skills:** do the skills check in `INDEX.md`, once per tool.
3. **Now:** read the top entries of `.agents/session-log.md` to see where things stand.
4. **On relevance:** `.agents/decisions.md` before you change a settled choice, and
   `.agents/backlog.md` before you take on deferred work. `.agents/README.md` says what each
   file in this directory is for.

A resume after context compaction counts as a boot. Re-run these steps before the next commit or
decision.

## Local to this repo

- **Full review on every addition:** before you commit a new or changed rule, skill or tool
  guidance in the steer, run all four passes of `ways-of-working/self-review.md` at full depth.
  Other projects build on the steer, so a weak rule spreads. Typo and log-only fixes need only
  the short pass.
- **Public repo:** commit no personal details, no machine paths, and no names of other projects.
- **No pull requests:** this repo pushes to `main` after the operator's yes. The push goes to
  every push URL of `origin`. Check each one after the push.
