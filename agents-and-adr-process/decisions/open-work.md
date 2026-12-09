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

## Requests

- **freemocap: four citation changes (one request; freemocap ADR-2QMW, PR: pending).** freemocap took
  `CITATIONS.md` and the block `AGENTS.md#sources` at 087eb97. `propose` wrote parts a, b, c and d into
  the working tree; they wait in `[kit.pending]` of freemocap. Not assessed for other repositories.
  - **a. Entry types: reword, STAGED, one line of text now and a check change later.** Fault: the kit
    text says "An entry is a BibTeX entry", but freemocap uses `urldate` and `version`, which are biblatex
    fields, and `tensorrtBatchSizing` was `@misc` for a manual. Proposed text in `CITATIONS.md`: "The
    file is biblatex. Use an entry type of the biblatex manual that `tools/check_references.py`
    accepts." Request: make `tools/check_references.py` accept the entry types of the biblatex manual
    (for example `@online`, `@software`, `@dataset`), then delete "that `tools/check_references.py`
    accepts" from the line. Until the kit answers, freemocap keeps the check as it is: it refuses
    `@online` with "Unsupported entry type", so an entry that a later pull would refuse cannot come in.
  - **b. An entry with no citation: add, about 15 lines.** Fault: the old local sentence "Preserve useful
    background references" kept 18 of 98 entries with no citation (2026-12-09): PR pages and source trees
    of project repositories, a copy of an entry that skellytracker owns, and a claim that became false.
    Proposed text: the new section "An entry with no citation" of `CITATIONS.md` (three conditions, then
    the place of the citation: `references.bib` for a built thing, a research note and
    `research/references.bib` for a refused option or an option that is not built). freemocap applies it now.
  - **c. A repository source is pinned: add, one line.** Fault: of the 16 GitHub URLs in `references.bib`
    of freemocap, 8 point at `main` or `master` and 1 at a repository root; 6 pin a full SHA and 1 a tag.
    The 2 GitHub URLs of `research/references.bib` pin a tag. The test pins a SHA only for an entry that a
    decision cites. Proposed text in `CITATIONS.md`: "An entry for a source in a repository points to a
    commit or a release, not to a branch that moves." freemocap does not change the 9 entries now.
  - **d. The citation check reads `.toml` files: add, one extension and one test.** Fault: `pyproject.toml`
    of freemocap holds the markers `[@uvDependencyOverrides]` and `[@astralUvDependencySources]`, and no
    check reads them. Proposed change: `.toml` in `EXTENSIONS` of `tools/check_references.py`, and the
    test `test_repository_check_reads_toml_comments` in `tools/test_references.py`. With it, freemocap
    passes (79 references, 0 errors).
