---
name: security-threat-review
description: Grounded security threat review of a codebase or system. Builds a system model from the code, derives threats from that model with STRIDE, checks coverage along fixed axes, verifies every finding against evidence, and produces one self-contained HTML report plus a machine-readable findings export. Use when asked for a threat model, security threat review, security analysis or hardening plan of a repository, service, platform or component. A periodic full scan; not for reviewing a single change or pull request.
---

# Security threat review

This skill is only a pointer. The review itself lives in agent-steer; don't copy it here, and
don't run it from memory.

1. Find the agent-steer clone: the one your boot reads the steer from. This skill is normally
   linked from inside it.
2. Read `agent-steer/ways-of-working/security-threat-review.md`.
3. Run the review it describes on the target you were given, follow its guardrails, and write the
   outputs and the final reply the way that file says.

If you can't find the agent-steer clone or `security-threat-review.md` in it, say so and stop.
