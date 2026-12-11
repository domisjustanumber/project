# 8VYF — SemVer in each repo: change notes, tools/release.py, and pinned releases in a product

**Status:** accepted, 2026-12-11 (user, two rounds of questions in the versioning task of this repository).

## Decision

1. **SemVer in each repo.** The version is `MAJOR.MINOR.PATCH`, with the pre-release forms
   `-alpha.N`, `-beta.N` and `-rc.N` only. A new stage starts at `.0`. At `0.y.z`, a break steps the
   minor version. The tag is `v<version>`, annotated, and it does not move. Python metadata holds the
   PEP 440 form. `__version__`, npm, Cargo and Tauri hold the SemVer form with no `v`. Build metadata
   is added only by a build.
2. **One version for each repo.** Each package of a repo has the repo version. A package gets its own
   version and `<package>-v<version>` tags only when it is published on its own schedule.
3. **Change notes set the step.** A change that a user can see adds
   `changes/<name>.<major|minor|patch>.md`. The largest kind since the last release sets the next
   version. towncrier writes `CHANGELOG.md` from the notes. Commit messages stay plain English.
4. **The tools.** bumpver writes the version into each file. `tools/release.py` (kit text) finds the
   next version (`next`), writes a note (`note`), runs towncrier and bumpver, commits and tags
   (`bump`), checks the files, the note names, a tag and the note of a branch (`check`), and pushes the
   commit and the tag in one atomic push after a yes (`publish`). bumpver does not commit, tag or push.
5. **Skills and checks.** The skills `add-change-note` and `release-version` are kit text in
   `.agents/skills/`. The pre-commit hook `versions` and the workflow `versions.yml` run
   `release.py check`. A PR that changes a path of `code_paths` needs a note or the label
   `no-change-note`. A tag push fails when the tag is not the version of the files. The block
   `versions` of `AGENTS.md` gives the rules to agents.
6. **Scope.** The repos that a freemocap installer contains take the process first, through the kit.
   The other repos take it when they choose.
7. **From CalVer.** A maintainer publishes the last CalVer release again as `1.0.0` from its tag, then
   yanks the CalVer releases, then publishes the SemVer releases.
8. **Pinned releases in a product.** A product pins each bundled repo by an exact version and by the
   tag of that version, never by a range or a branch. Its CI checks that the tag and the package
   version agree, and fails a release build that has a branch source. The build records the name,
   version, tag and commit of each bundled repo, shows them in the app and attaches them to the
   release.
9. **The kit version.** The kit has its own SemVer version in `manifest.toml`, its own change notes
   and `kit-v<version>` tags. A major version is a change that a repo must act on when it pulls. A
   repo gives kit text back only to this repository and takes kit text only from it.
10. **Spec versions.** A file format has a SemVer spec version that skellyspecs owns. A release of a
    repo does not change it. A changed spec takes the version of the first app release that writes it.

## Reason

- The user, in words: "I want a single process for defining and bumping version numbers of repos
  across the freemocap org. I want to use SemVer everywhere".
- The user, in words: "implement version tags when importing the sub skelly repos into freemocap,
  especially when building the installer, so that we know exactly which version of a skelly gets
  used, not just a commit tag." The user also said: "no version ranges, exact pins only".
- Before, the repos used three schemes (SemVer with bumpver, CalVer with bumpver, a fixed `0.1.0`).
  No repo had a changelog, a check that its version files agree, or a record of why a bump was major,
  minor or patch. The installer cloned the head of a branch of each skelly.
- Change notes record the reason of each step in the PR that makes the change. They do not need a
  commit-message format, so the plain English commits of the kit stay.
- A separate publish step lets the user see the commit and the tag before they become public. One
  atomic push sends both, or neither.
- The user, in words, on the kit: "The path should only ever be repo using the kit <> project repo,
  never cross-repo as that would become a cross-dependency disaster."
- The user, in words, on specs: "So if skellycam 2.0.0 and 2.0.1 and 2.2.0 all use the same file
  format, the spec version would be 2.0.0 until a new version of skellycam writes something
  different." The user then chose "first app that writes it" for the number of a changed spec.

## Consequences

- Each adopting repo adds bumpver and towncrier to its dev group, a bumpver config, `CHANGELOG.md`,
  the label `no-change-note` and the `[versioning]` table of `kit.toml`.
- freemocap changes its installer checkout, its build info and its workspace sources. The CalVer repos
  need a maintainer on PyPI for the move.
- The spec-version rule replaces skellytracker ADR-6GE2. skellyspecs records it.

## Evidence

- The review of each freemocap repo, 2026-12-11: two SemVer repos, five CalVer repos, the others a
  fixed version. `tools/checkout_ci_dependencies.py` of freemocap clones a branch head.
- `bootstrap/tools/tests/test_release.py` tests the next version, the checks, `note`, `publish` and,
  with bumpver 2026.1132 and towncrier 26.9.0, a full `bump`.

## Alternatives rejected

- **Conventional Commits.** The kit writes commits as one plain English sentence, and a commit format
  cannot record a change that has no single commit.
- **bumpver pushes.** It pushes without a separate yes, and its commit can take other staged files.
- **release-it in each repo.** It needs Node in each Python repo. bumpver already writes the versions
  of freemocap and skellycam.
- **Version ranges in a product.** A range lets a build take a release that nobody tested with it.

## Open work

See [open-work.md](../open-work.md).
