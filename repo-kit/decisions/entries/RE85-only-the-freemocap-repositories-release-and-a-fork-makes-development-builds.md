# RE85 — Only the freemocap repositories bump a version and release, and a fork makes development builds

**Status:** accepted, 2026-12-14 (user, in the kit session).

## Decision

This entry adds to [ADR-1XYE](1XYE-a-release-goes-through-a-pr-and-ships-only-in-the-installers.md).

1. **Upstream only.** Only a repository of the freemocap organization on GitHub bumps a version, makes a
   release tag and releases. `bump` and `publish` of `tools/release.py` refuse a remote of another owner.
   `next`, `note` and `check` work in a fork.
2. **A fork.** A fork can build the full installers for each system, with no signature. Each such build is
   a development build. It changes no version and makes no tag.
3. **Branch sources.** The check that refuses a branch source (rule 8 of
   [ADR-8VYF](8VYF-semver-versions-change-notes-and-pinned-releases.md)) applies to a release build only.
   A development build can take branches.

## Reason

- The user, in words: "releases will only ever come from upstream freemocap. I need to be able to build
  the full (unsigned) installers from my fork, but they will only ever have development builds on them.
  Any formal bumping of versions to alpha etc will need to be done by freemocap."
- The remote `origin` of a fork clone is the fork. Without the refusal, `publish` tags the fork.

## Evidence

- `tools/tests/test_release.py` tests the refusal with the URL of a fork, of another host and of no remote.
- freemocap ADR-WH3F (branch `agent/installer-build`, 2026-12-14) signs the installers only in
  `freemocap/freemocap` and builds them with no signature in a fork.

## Alternatives rejected

- **A key of `kit.toml` for the owner.** Each repo has the same owner, and a fork could change the key.

## Open work

See [open-work.md](../open-work.md).
