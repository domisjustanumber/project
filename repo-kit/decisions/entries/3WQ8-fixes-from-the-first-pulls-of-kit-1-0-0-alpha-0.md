# 3WQ8 — Fixes from the first pulls of kit 1.0.0-alpha.0

**Status:** accepted, 2026-12-14 (user, answers Q18 and Q24 of the kit session).

## Decision

1. **The limit of `open-work.md`.** An agent does not propose a higher limit. When a normative document
   has no list for the items that move out, the list is a subsection of a last section "Not built, not
   verified, weak points". [`SIZE-LIMITS.md`](../../root/.agents/skills/change-decision-log/SIZE-LIMITS.md)
   holds the rule.
2. **The merge of a lane.** Work with low risk is ready to merge on green after one review round. The
   merge itself needs the word of the user.
3. **The tree rule of certify.** `version` of `certify-tree-rule.toml` is 3. The pattern `.agents/**`
   came in with no new version.
4. **The skill table.** `.agents/skills/README.md` does not link a skill that a repo can skip.

## Reason

- Three sessions took the kit at 7bf7f12 in skellycam, skellytracker and freemocap, and reported these
  faults on 2026-12-14.
- Rule 1 is a rule of the user for skellycam (skellycam ADR-2BWG). It applies to each repo.
- The skill `lanes-and-worktrees` said "merges on green", against the rule of `AGENTS.md`.
- The header of `certify-tree-rule.toml` tells that each change adds 1 to `version`.

## Consequences

- Rule 3 changes the `tree_rule` value in the certify report of each repo that takes the tree rule. In a
  test pull of skellycam, the value went from 2.3 to 3.3, and five tests of `test_build_info.py` that
  expect the old value failed.

## Open work

See [open-work.md](../open-work.md).
