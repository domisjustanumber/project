# XV3B — A product release is a set of exact repo versions: independent SemVer, exact pins in each repo, and releases from the bottom up

**Status:** accepted, 2026-12-11 (user, one round of questions in the task "Coordinate version
numbers across FreeMoCap and the skelly repos").

## Decision

This entry adds to [ADR-8VYF](8VYF-semver-versions-change-notes-and-pinned-releases.md). It
changes no rule of 8VYF.

1. **Each repo keeps its own version.** Each repo of a product has its own SemVer version, as 8VYF
   rule 1 says. The repos do not share one version (lockstep). A product release is the record of
   which version of each repo goes with it.
2. **The pins of the product are the one source.** The exact pins of the product (8VYF rule 8) are
   the only source of the record. CI writes `versions.json` from them for each release. The release
   notes of the product list the version of each bundled repo. The About screen shows them. A table
   in the docs of the product is made from the `versions.json` files.
3. **Exact pins in each repo.** A repo that depends on another repo of the product pins it by an
   exact version and by its tag, not by a range and not by a commit. This applies to each library,
   not only to the product.
4. **One version of a shared repo.** When two or more repos pin the same repo, they all pin the same
   version. A check in the product fails when two pins of one repo give different versions.
5. **A release of a shared repo goes up the chain.** When a shared repo releases, each repo that pins
   it makes a patch release that only moves that pin. Then the product moves all of its pins in one
   PR.
6. **Releases between product releases.** A repo of the product releases when it needs to, on PyPI
   and in its own app. The pin of the product does not move until a PR of the product moves it.
   That PR adds a change note to the product: `patch` for a fix, `minor` for a change that a user
   can see.
7. **An urgent fix.** When users need a fix of a repo before the next product release, the product
   makes a patch release that only moves that pin.
8. **Find newer releases.** A check in the product lists the releases of its repos that are newer
   than its pins. A person moves the pins. No bot opens a PR.
9. **Release order.** A product release goes from the bottom of the dependency chain to the top. A
   repo releases only after each repo that it pins has its release. The product releases last.
10. **Pre-releases.** A final release of the product fails its check when a pin is a pre-release. A
    pre-release of the product can pin pre-releases.
11. **Major versions stay independent.** A break in a repo steps the major version of that repo
    only. The product steps its major version only when the product itself breaks.
12. **One shared first version.** The repos of a product can start the new scheme at one shared
    version, together with the product. After that start, the versions move apart.

## Reason

- The user, in words: "Make it clear which versions of skelly repos belong with which version of
  freemocap. I had originally envisaged them all having the same number on the release of
  freemocap". Rule 2 gives the clear record. Rule 12 gives the same number at the start.
- The user, in words: "What about a scenario where we release skellycam or skellytracker in between
  releases of freemocap?" Rules 6, 7 and 8 answer it.
- The user, in words, on ranges in libraries: "no, I want to make sure we're using exact pins across
  the board to avoid unexpected behaviour in the built product." Rule 3 follows. Rules 4 and 5
  follow from rule 3: with exact pins, two different pins of one shared repo cannot install.
- The user, in words, on the spec numbers: "it's quite likely that skellycam would release before
  freemocap". Rule 9 lets a repo release before the product. Rule 12 shares a version, not a day.
- Lockstep makes each repo release when one repo changes, or the numbers stop matching. A break in
  one repo also steps the major version of each repo. Then a version no longer tells a user what
  changed in that repo, which 8VYF rule 3 requires.
- The spec version of a file format does not follow an app version. skellyspecs steps it and
  records the app release that first wrote it (the skellyspecs task).

## Consequences

- A release of a shared repo, for example a logging library, makes a patch release of each repo
  that pins it before the product can take it.
- A user who installs a library from PyPI gets the exact versions that the library pins. Two
  libraries that pin different versions of one shared repo cannot install together.
- The product needs two checks: one for two different pins of one repo, and one that lists newer
  releases.

## Evidence

- freemocap `development` at c4b0f86, 2026-12-11: `tools/checkout_ci_dependencies.py` clones the
  head of a branch of each skelly and prints the commit only. `freemocap/build_info.py` records the
  freemocap commit and tag only. skelly_synchronize comes from the git branch `philip/rewrite`.
- skellycam `development` at dd32fe3 pins skellylogs and skellypings by commit. skellyforge
  `development` at 3f92714 depends on skellylogs. freemocap depends on skellylogs too.
- Read 2026-12-11: Lerna has a fixed mode and an independent mode
  (https://lerna.js.org/docs/features/version-and-publish). torchaudio takes the torch version
  (https://docs.pytorch.org/audio/2.8/installation.html). Spring Cloud projects release on their
  own schedules, and a release train publishes a BOM of the versions that go together
  (https://github.com/spring-cloud/spring-cloud-release/wiki/Release-Train-Naming-Convention).

## Alternatives rejected

- **Lockstep: one version for each repo.** See Reason.
- **Ranges in libraries, exact pins only in the product.** The user chose exact pins in each repo.
- **Major versions that stay in step.** A major version with no break gives a wrong signal.

## Open work

See [open-work.md](../open-work.md).
