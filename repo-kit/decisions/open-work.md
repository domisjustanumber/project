# Open work

This file holds the open work of the [decision log](README.md) of the kit. Read the items that
apply to your task. Delete an item when its work is done. The PR that closes an item records the
result.

- **The merge of the kit to upstream.** The kit merges to `main` of freemocap/project in one PR, after the
  fixes of 2026-12-14 (user, 2026-12-14). Ask the user before you open the PR. Until then the kit work
  merges into `dom/agents-and-adr-kit` ([ADR-B1QZ](entries/B1QZ-two-way-kit-sync.md)).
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
- **The path of the certify report format.** The format moves from skellycertify to
  `certify-reports/report-format.md` of skellyspecs (branches `agent/semver-format-versions` and
  `agent/camera-model-identity` of the two repos, not merged on 2026-12-14). After the merge, change each
  kit text that names `report-format.md` of `{{CERTIFY_REPO}}`: section 4 of `AGENTS.md`, the skills
  `verify-on-other-systems` and `kit-or-local`, `certify-tree-rule-cases.toml` and the comment in
  `kit.toml`. Until then the text is correct.
- **The module templates.** `module/` is not in `manifest.toml`. A repo copies it one time
  ([ADR-B1QZ](entries/B1QZ-two-way-kit-sync.md)).
- **The kit tests in CI.** The workflow of this repo runs the unittest tests in `tests/`. It does not
  run the pytest tests of `root/tools/tests/`. Run them on Linux and Windows (user, 2026-12-14) when the
  next item is done. Leave out the `.gitignore` test of `test_private_data.py`: it cannot pass in the
  kit folder, because the kit is not a repo.
- **Two fixes that skellycam proposes.** Three tests of `test_move_agent_history.py` fail on Windows,
  because `/work/camera` is not an absolute path there. `release.py bump` does not update `uv.lock`, so
  `uv sync --locked` fails on the release commit. The kit covers `uv.lock` only, not
  `package-lock.json` (user, 2026-12-14). freemocap deletes its wrapper
  `tools/bump_version.py` when the kit has this fix (user, 2026-12-14). In `uv.lock`, only the version
  line of the package of the repo can change.
- **The refusal of `kit_sync.py pull`.** When two or more units need `--replace`, the refusal shows
  only the diff of a unit that the command did not name. It gives no hint to name all of them in one
  command. The README gives the steps.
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
- **Installer builds in a fork.** freemocap: the branch `agent/installer-build` builds with no signature in a
  fork (its ADR-WH3F). skellycam: its installer workflow still stops in a fork, because it needs the signing
  secrets. In both, the job `release` runs for each `v*` tag, also in a fork: run it only in the freemocap
  repository. A development build shows the same version as the last release, so the app must also show that it
  is a development build ([ADR-RE85](entries/RE85-only-the-freemocap-repositories-release-and-a-fork-makes-development-builds.md)).
- **The PyPI workflows.** skellytracker, skellyforge, skellysync and freemocap_blender_addon publish to
  PyPI on each `v*` tag. Each repo deletes that workflow before its first SemVer tag. Else the tag
  publishes the package ([ADR-1XYE](entries/1XYE-a-release-goes-through-a-pr-and-ships-only-in-the-installers.md)).
- **CalVer configs.** skellytracker, skellyforge, skellysync and freemocap_blender_addon change the
  bumpver config to SemVer in the change that takes the kit ([ADR-1XYE](entries/1XYE-a-release-goes-through-a-pr-and-ships-only-in-the-installers.md)).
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
- **Automation between repos (later).** These two ideas wait until each repo has SemVer and exact pins
  (user, 2026-12-14). A PR of a skelly runs the fast tests of freemocap against its commit. A tag of a
  skelly opens a PR in freemocap that moves the pin. The second idea changes rule 8 of
  [ADR-XV3B](entries/XV3B-a-product-release-is-a-set-of-exact-repo-versions.md), "No bot opens a PR" ([ADR-1XYE](entries/1XYE-a-release-goes-through-a-pr-and-ships-only-in-the-installers.md)).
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
