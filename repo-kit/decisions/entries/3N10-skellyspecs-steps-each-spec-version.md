# 3N10 — skellyspecs steps each spec version and records the first app release that wrote it

**Status:** accepted, 2026-12-11 (user; answer Q15 of the skellyspecs task "Move file format
versions into skellyspecs as SemVer").

## Decision

This entry replaces the last sentence of rule 10 of
[ADR-8VYF](8VYF-semver-versions-change-notes-and-pinned-releases.md). The other rules of 8VYF do
not change.

1. **Version step.** When a file format changes, skellyspecs steps its spec version in SemVer by
   its own rules: a major version for a change that an older reader cannot read, a minor version for
   an added field, and a patch version for a fix. The spec version does not take the version of an
   app release.
2. **Record.** `formats.toml` of skellyspecs gives the current version of each format. For each
   released version, it records the app release that first wrote it.
3. **Pre-release.** A spec version that no final app release wrote is a pre-release `X.Y.Z-alpha.N`.
4. **Writer.** An app writes the newest spec version that it implements. A release of an app that
   does not change a format does not change the spec version.

## Reason

- The user, in words: "it's quite likely that skellycam would release before freemocap". Each repo
  has its own SemVer version ([ADR-XV3B](XV3B-a-product-release-is-a-set-of-exact-repo-versions.md)).
  So the take folder, which skellycam and freemocap both write, can have no single "first app"
  version that agrees with each writer.
- The user then said yes to Q15: skellyspecs steps its own SemVer, and `formats.toml` records the
  first app release that wrote each spec version. skellyspecs ADR-YA05 holds the details.

## Consequences

- The kit README section on versions and the `versions` block of `AGENTS.md` do not tell a repo to
  give a spec the number of an app release.
- A repo that changes a file format asks skellyspecs for the new spec version. It does not set the
  spec version itself (skill `add-change-note`).

## Alternatives rejected

- **The version of the first app release that writes the spec** (the old rule 10). Two apps write
  one format, and they release on different days with different versions.
