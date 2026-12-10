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
- **kit_sync when a repo takes a unit that it skipped (freemocap, kit 39fac7a).** `pull --replace` of
  one such unit is refused while another skipped unit differs, and shows only the diff of that other
  unit; the refusal gives no hint to replace all of them in one command. After the pull, a tool stops
  on its missing `kit.toml` table, and a new block needs its marker lines by hand. The README does not
  list these steps.

## Requests

- **Move-out rule of a full open-work.md (skellycam ADR-YJB5 item 3).** At 90% of the limit, items
  move out by kind. The user accepted skellycam's text, which names skellycam spec sections. The
  generic kit wording ("the normative document that owns the work", lists that `AGENTS.md` names)
  waits for the yes of the user. Place: after the hard-limit rule of the skill change-decision-log.
- **Tests send no request to a real service (skellycam ADR-8HHG, proposed).** A harness blocks each
  network request by default, and allows only a server that the test started on a port that the
  system chose. It waits for the user. The kit has no test-rules block; the place is not chosen.
