# Mutation Pass

Run this when a change touches a security or state rule: an authorization check, a validation, a
uniqueness or ownership condition, an expiry. It is part of the counter-checks in
[self-review.md](self-review.md), kept in its own file because most changes don't need it.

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
