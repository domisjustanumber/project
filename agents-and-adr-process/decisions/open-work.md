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
- **kit_sync and the kit version.** `pull` records the kit version in `[kit]` of `kit.toml`, prints
  the kit change notes since that version, and stops at a new major version until the user confirms.
  This waits for the change of the kit layout and of the place where `pull` finds the kit, which
  fetches the `kit-v` tag ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
- **The first kit release.** Tag `kit-v1.0.0` after the change of the kit layout merges. Until then
  the kit version stays `1.0.0-alpha.0`, with no tag
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
- **The adoption of SemVer, in this order.** First skellylogs and skellypings. Then
  skellyforge, skellysync, freemocap_blender_addon and skellytracker, which move from CalVer. Then
  skellycam. Last freemocap, which pins each of them. Each repo adds a bumpver config, `CHANGELOG.md`,
  `[versioning]` and the label `no-change-note`. The first SemVer release of each of these repos is
  `2.0.0` (or a pre-release of it), the same version as the freemocap `2.0.0` release. A repo can
  release before freemocap, for example skellycam
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md), [ADR-XV3B](entries/XV3B-a-product-release-is-a-set-of-exact-repo-versions.md)).
- **The PyPI move from CalVer.** For skellycam, skellytracker, skelly_synchronize, skellyforge and
  skelly_viewer, a maintainer publishes the last CalVer code again as `1.0.0`, then yanks the CalVer
  releases ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
- **The freemocap installer pins.** In freemocap: an exact version and a `tag` for each skelly source;
  `tools/checkout_ci_dependencies.py` clones the tag and checks the package version; a tag build fails
  on a branch source; `build_info.py` records each skelly; the About screen, the telemetry and a
  `versions.json` release asset show them; the workspace commands check out the tags. skellysync gets
  a tag on the code that freemocap uses (now the branch `philip/rewrite`). The release notes list
  each skelly version, and the freemocap docs get a table made from the `versions.json` files. Two
  checks: one fails on two different pins of one skelly, one lists newer skelly releases. The
  release CI also reads `[tool.skellyspecs]` of each pinned skelly and fails when a repo writes a
  format major that another repo of the set cannot read (rule of skellyspecs)
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md), [ADR-XV3B](entries/XV3B-a-product-release-is-a-set-of-exact-repo-versions.md)).
- **Exact pins between the skellies.** skellycam pins skellylogs and skellypings by commit, and
  skellyforge depends on skellylogs with no version. Each changes to an exact version and a tag,
  the same versions that freemocap pins ([ADR-XV3B](entries/XV3B-a-product-release-is-a-set-of-exact-repo-versions.md)).
- **Repo fixes before SemVer.** freemocap_blender_addon builds `bl_info["version"]` from the integers of
  `__version__`, which fails on a pre-release. freemocap writes `__version__` with a `v`. skellycam,
  freemocap and the sdk have packages that bumpver does not bump. skellyspeak needs a first version
  above its old tag `v4.0.6`. skellydocs keeps `release-it` or moves to bumpver when it adopts
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
- **basic_repo_cookiecutter.** The template has the CalVer setup. It gets the SemVer setup of the kit
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).

## Requests
