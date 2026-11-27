---
name: full-review
description: Run the four-pass review (checks, counter-checks, devil's advocate, self-critique) on the work in front of you, at full depth, and report each pass. Use when the operator asks for a "full review", or before calling hard-to-reverse, security-relevant, or foundational work done.
---

# Full review

This skill is only a pointer. The review itself lives in agent-steer; don't copy it here, and
don't run it from memory.

1. Resolve this file's real path. It is normally a symlink into an agent-steer clone, so use the
   resolved path (for example, `realpath` on this file), not the path you were given: a relative
   path taken from the link's location points to the wrong place.
2. From that real path, read `../../ways-of-working/self-review.md`.
3. Run all four passes it describes on the work in front of you, at full depth whatever the size
   of the work, and report them the way that file says: findings first, one heading per pass.

If `self-review.md` can't be found, say so and stop.
