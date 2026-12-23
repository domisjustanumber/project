# 908M — A file format changes in skellyspecs first, and the kit states it in each repo

**Status:** accepted, 2026-12-23 (user, in the session on the checks of each file format). An agent
wrote the text of the block.

## Decision

1. The block `file-formats` of `AGENTS.md` is a kit unit. It says that `skellyspecs` owns the format of
   each shared file, that a spec change lands there first, and that one commit then moves the code, the
   pin and the declared versions.
2. A new row in the expected results of a suite needs the agreement of the user.
3. The procedure stays in `implementer-guide.md` of `skellyspecs`. The block points to it, and it takes the
   name of the repository from the value `CERTIFY_REPO`, which names the same repository.
4. A repo that writes and reads no file of a spec skips the block.

## Reason

- On 2026-12-23, the instructions of skellycam, freemocap and this workspace did not name `skellyspecs`. An agent
  could change a file there and learn of the rule only from a failed test, or not at all when no suite
  covers that file.
- A row in the expected results makes a failed test pass. So it is the easy way around the rule.

## Consequences

- `AGENTS.md` of each repo that takes the kit has one more section of 8 lines after a `pull`.
- A repo whose `CERTIFY_REPO` is still `skellycertify` changes it to `skellyspecs` before the `pull`, as the
  change note of the report format says.
- skellytracker and the exporters keep their own longer rules on the sidecars.

## Open work

None.
