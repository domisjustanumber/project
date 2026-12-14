# 1XYE — A release goes through a PR, its tag comes after the merge, and 2.0 ships only in the installers

**Status:** accepted, 2026-12-14 (user, answers Q8, Q14, Q20, Q21 and Q22 of the kit session).

## Decision

This entry replaces these parts of
[ADR-8VYF](8VYF-semver-versions-change-notes-and-pinned-releases.md): in rule 4, the tag of `bump` and
the atomic push of `publish`; and all of rule 7. It replaces the words "on PyPI and" in rule 6 of
[ADR-XV3B](XV3B-a-product-release-is-a-set-of-exact-repo-versions.md). The other rules do not change.

1. **The release PR.** `tools/release.py bump` makes the commit `Release v<version>.` and no tag. The
   commit goes to the release branch through a PR. This is the same in each repo, also when its release
   branch has no protection.
2. **The tag.** After the merge, a person with write access runs `tools/release.py publish` on the
   merged commit. It refuses a commit that is not on a release branch of the remote, that fails
   `check`, or that holds a newer change note. It makes the annotated tag and pushes only the tag.
3. **Installers only.** PyPI was for v1. From 2.0, freemocap and each repo in it ship only through the
   installers. Each repo deletes its PyPI workflow before its first SemVer tag. The v1 releases stay
   on PyPI as they are.
4. **CalVer.** A repo changes its bumpver config to SemVer in the change that takes the kit.
   `release.py check` stays strict and refuses a CalVer version. `bump` ignores old CalVer tags.
5. **No automation between repos now.** A tag of one repo starts nothing in another repo.

## Reason

- The user, in words: "2.0 onwards will only be installed via the installers, the whole pip process
  was a v1 only thing." The user also said: "The goal is everything onto SemVer".
- skellytracker requires a PR with one approval for `main`, so GitHub refuses a push of the release
  commit. A PR and then a tag works with that rule and needs no bypass.
- A squash merge or a rebase merge makes a new commit. A tag made before the merge is then not on the
  release branch.
- A tag starts the installer builds, and it cannot move. The check of the merged commit comes
  before the tag for this reason.

## Consequences

- A release has two steps of a person: the merge and the tag.
- The names `skellylogs`, `skellypings` and `freemocap_blender_addon` on PyPI are not needed. But
  skellyforge depends on `skellylogs` by name. If it published to PyPI, a user could get the package
  of another person.

## Evidence

- Read 2026-12-14: skellytracker, skellyforge, skellysync and freemocap_blender_addon publish to PyPI
  on each `v*` tag. freemocap and skellycam build installers on each `v*` tag. No workflow starts
  a workflow of another repo.
- freemocap 1.8.2 on PyPI pins skellycam, skellyforge, skellytracker and the others by exact CalVer
  versions.
- `tools/tests/test_release.py` tests `publish` against a bare remote, and `bump` with the tag
  `v2025.09.1097` and bumpver 2026.1132.

## Alternatives rejected

- **A bypass of the branch protection for maintainers.** It gives two processes, and the release
  commit gets no review.
- **`check` passes a CalVer config.** A repo could then stay on CalVer with no sign.
- **PyPI names that the project reserves.** No package of 2.0 goes to PyPI.

## Open work

See [open-work.md](../open-work.md).
