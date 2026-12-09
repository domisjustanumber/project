# Open work

This file holds the open work of the [decision log](README.md) of the kit. Read the items that
apply to your task. Delete an item when its work is done. The PR that closes an item records the
result.

- **The merge branch of the kit.** For now the kit work merges into `dom/agents-and-adr-kit`
  (user, 2026-11-23: "everything gets merged into dom/agents-and-adr-kit for now"). The branch
  of freemocap/project that `dom/agents-and-adr-kit` merges to is not chosen
  ([ADR-B1QZ](entries/B1QZ-two-way-kit-sync.md)).
- **The adoption of the other repos.** skellycam is the pilot. skellytracker removes
  `tools/sync_bootstrap_kit.py` and takes `kit_sync.py`. skellyspecs, freemocap and skellycertify
  take the kit when they choose. Then the section "Keep the kit current" of the kit README goes
  ([ADR-B1QZ](entries/B1QZ-two-way-kit-sync.md)).
- **The module templates.** `module/` is not in `manifest.toml`. A repo copies it one time
  ([ADR-B1QZ](entries/B1QZ-two-way-kit-sync.md)).
- **The kit tests in CI.** The workflow of this repo runs the unittest tests in `tests/`. It does not
  run the pytest tests of `bootstrap/tools/tests/`. One of them, the `.gitignore` test of
  `test_private_data.py`, cannot pass in the kit folder, because the kit is not a repo.
- **skellytracker and the rule that no file in `tools/` imports the product.** The kit took the
  rule at 4d908c7 (skellycam ADR-93K1; the user's answers Q982 and Q1005 in skellycam ADR-JT9R).
  In skellytracker, 6 tools and 13 tests in `tools/` import `skellytracker`, and its ADR-2DJ8
  keeps them there. A new skellytracker entry replaces ADR-2DJ8 and moves those files before its
  next `pull`. Until then the new test fails there.

- **kit_sync when a repo takes a unit that it skipped (freemocap, kit 39fac7a).** `pull --replace` of
  one such unit is refused while another skipped unit differs, and shows only the diff of that other
  unit; the refusal gives no hint to replace all of them in one command. After the pull, a tool stops
  on its missing `kit.toml` table, and a new block needs its marker lines by hand. The README does not
  list these steps.

## Requests
