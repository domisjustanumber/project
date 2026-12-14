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
  ([ADR-B1QZ](entries/B1QZ-two-way-kit-sync.md)). The skellytracker tool looks for the old folder
  name `agents-and-adr-process/`, so it does not find the kit after the rename to `repo-kit/`.
- **The camera media check in skellyfileformat (user, 2026-11-17).** Take the units
  `tools/check_camera_media.py`, `tools/tests/test_camera_media.py`, the `camera-media` hook, the
  rule of section 8 of `AGENTS.md` and the skill `commit-files`, with the default golden list
  `golden/`. Add an entry for the rule: entry 0001 is absorbed there. A run of the tool from outside
  on 2026-11-17 found no media outside `golden/`. The hook and CI were not checked.
- **The camera media check in skellytracker (user, 2026-11-17).** Take the same units, or put the
  rule into its skill `stack-commit`; the skellytracker session decides. Set `golden_paths` to its
  golden folders, if any. Add an entry for the rule. A run from outside on 2026-11-17 found no media in
  937 tracked files of the checked-out branch. The worktrees `skellytracker-native-jpeg` and
  `skellytracker-node-redesign` and their hooks were not checked.
- **The module templates.** `module/` is not in `manifest.toml`. A repo copies it one time
  ([ADR-B1QZ](entries/B1QZ-two-way-kit-sync.md)).
- **The kit tests in CI.** The workflow of this repo runs the unittest tests in `tests/`. It does not
  run the pytest tests of `root/tools/tests/`. One of them, the `.gitignore` test of
  `test_private_data.py`, cannot pass in the kit folder, because the kit is not a repo.
- **kit_sync when a repo takes a unit that it skipped (freemocap, kit 39fac7a).** `pull --replace` of
  one such unit is refused while another skipped unit differs, and shows only the diff of that other
  unit; the refusal gives no hint to replace all of them in one command. After the pull, a tool stops
  on its missing `kit.toml` table, and a new block needs its marker lines by hand. The README does not
  list these steps.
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
  freemocap and the sdk have packages that bumpver does not bump. In freemocap, bumpver also does
  not bump `CITATION.cff` (alpha.21) and `DEFAULT_VERSION` of `freemocap-docs/` (alpha.6); the app is at
  alpha.26. skellyforge removes `.github/workflows/bump_version.yml`, which makes a CalVer bump.
  skellyspeak needs a first version above its old tag `v4.0.6`. skellydocs keeps `release-it` or moves to bumpver when it adopts
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
- **The PyPI names that do not exist.** PyPI has no project `skellylogs`, `skellypings` or
  `freemocap_blender_addon` (read 2026-12-14). Another person can take a name. pip also cannot install a
  published skellycam that pins skellylogs and skellypings by an exact version. A maintainer registers
  the names before the first SemVer release. The add-on is on PyPI only as
  `ajc27-freemocap-blender-addon` ([ADR-XV3B](entries/XV3B-a-product-release-is-a-set-of-exact-repo-versions.md)).
- **Old CalVer tags stop `release.py bump`.** When the bumpver pattern starts with `v`, bumpver reads a
  tag such as `v2025.09.1097` as the current version and refuses `v2.0.0-alpha.7`. skellycam has this
  pattern and this tag. A test on 2026-12-14 with bumpver 2026.1132 failed with the pattern
  `vMAJOR.MINOR.PATCH[-TAG.NUM]` and passed with the pattern of the kit README, which has no `v`. Give
  `--ignore-vcs-tag` to bumpver in `tools/release.py`, and add a test with a CalVer tag
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
- **A release to a branch that requires a PR.** `release.py publish` pushes the commit and the tag to the
  release branch. A rule of skellytracker requires a PR for `main` (read 2026-12-14), so GitHub refuses
  the push of a person who cannot bypass the rule. freemocap, skellycam and skellysync also protect
  `main`; their rules were not read. Choose a bypass, or a tag on the merged commit after the PR
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
- **Tests of freemocap on a PR of a skelly (idea, not decided).** A PR of a skelly runs the fast tests of
  freemocap against its commit. Then a break shows before the release of the skelly, not when freemocap
  moves its pin ([ADR-XV3B](entries/XV3B-a-product-release-is-a-set-of-exact-repo-versions.md)).
- **basic_repo_cookiecutter.** The template has the CalVer setup. It gets the SemVer setup of the kit
  ([ADR-8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
- **The setting for the upstream-skills workflow.** Turn on "Allow GitHub Actions to create and
  approve pull requests" in the repository settings of freemocap/project, and of each fork that runs
  the workflow, when the kit reaches the default branch. Until then the workflow cannot open its PR
  ([ADR-T8VP](entries/T8VP-writing-for-agents-is-an-imported-kit-skill.md)). The steps are in
  [Turn on the workflow](../README.md#turn-on-the-workflow).

## Requests
- **The UI style unit in freemocap and skellycam.** Both hold the tools, the skill and the UI rule
  as local files on the branch `agent/ui-style-system` of the forks. With the next
  `tools/kit_sync.py pull`, they become kit units. Fill in `[values]` and `[check_ui_style]`, and
  keep the style copy from freemocap as a local rule
  ([ADR-8NNK](entries/8NNK-the-ui-style-system-is-a-kit-unit.md)).
