# Workspace source provenance

The outer workspace owns the citations of the workspace tooling and the agent guidance. Each
independent checkout owns its own bibliography. The workspace bibliography is the root
`references.bib`.

The markers and the entries follow the rules of the kit:
[`repo-kit/root/CITATIONS.md`](repo-kit/root/CITATIONS.md), sections "Marker", "Entry" and "An entry
with no citation". The entries are biblatex, with each value in braces.

## Check

Run `poe check-references`. It runs the citation checker of the kit on the workspace root:
`repo-kit/root/tools/check_references.py --root .`. The checker skips `repos/`, `worktrees/`,
`repo-kit/`, the legacy checkout folders, the local agent folders and generated folders. The checks
find a syntax error and a key with no entry. They cannot find a false claim or an address that does
not open.
