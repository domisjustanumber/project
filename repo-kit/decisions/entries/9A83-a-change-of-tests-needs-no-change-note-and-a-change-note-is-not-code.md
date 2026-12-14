# 9A83 — A change of tests needs no change note, and a change note does not make a certify tree modified

**Status:** accepted, 2026-12-14 (user, in the kit session).

## Decision

1. **Tests need no note.** `[versioning]` of `kit.toml` has the key `no_note_paths`: patterns of paths in
   `code_paths` whose change needs no change note, for example `"**/tests/**"`. The default is none.
2. **A change note is not code.** The shared tree rule of certify allows `changes/**`. `version` of
   `certify-tree-rule.toml` and of `certify-tree-rule-cases.toml` is 4.

## Reason

- The skill `add-change-note` says to write no note for a change of tests. In a repo that holds its tests
  in the package, `release.py check --notes` still asked for one. skellycam saw it with a change of only
  `skellycam/tests/pace.py` (report of its session, 2026-12-14).
- A change note is text for the changelog. It changes nothing that a certify run measures. Before this
  entry, a note that was not committed gave `tree_modified: true`.

## Consequences

- Rule 2 changes `tree_rule` in new reports, because it changes the rule file. Old reports stay as
  they are.
- A test that expects version 3 of the rule or of the cases needs the new number: one in skellycam and
  one in freemocap on 2026-12-14.
- A repo sets `no_note_paths` after it has the new `tools/release.py`. The older tool stops at an
  unknown key.

## Alternatives rejected

- **`bump` also writes `package-lock.json`.** The kit covers `uv.lock` only (user, 2026-12-14).
  `npm ci --dry-run` passes with the old version lines in skellycam.

## Open work

None.
