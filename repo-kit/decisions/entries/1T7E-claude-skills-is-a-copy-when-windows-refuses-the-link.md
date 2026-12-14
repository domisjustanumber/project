# 1T7E — .claude/skills is a generated copy when Windows refuses the symbolic link

**Status:** accepted, 2026-12-14 (user, answers Q15 and Q23 of the kit session).

## Decision

This entry replaces the directory junction in rule 3 of
[ADR-F3BD](F3BD-the-kit-fits-the-workspace-layout-and-rules.md). The other rules do not change.

1. **The copy.** When Windows refuses the symbolic link, `tools/link_skills.py` copies
   `.agents/skills` to `.claude/skills`. git does not track the copy. The tool replaces a junction of
   an older version with the copy.
2. **The update.** The hook `skills-link` runs the tool at each commit, checkout and merge. It is in
   its own block, `skills-link-hook`, so a repo whose own git hooks use those places can skip it and
   keep the other kit hooks. The option `--check` and the hook `skills-link-make` are gone.
3. **An edit in the copy.** The tool keeps the SHA-256 of each copied file. It does not overwrite an
   edited or a new file of the copy. It names the file and stops the commit.
4. **Links.** `tools/check_links.py` refuses a link into `.claude/skills/`.

## Reason

- The user asked for "a script rather than relying on an agent rule that might get missed".
- git on Windows follows a junction. It cannot remove a worktree that holds one, and a checkout of a
  commit that tracks `.claude/skills/` writes into `.agents/skills/`.
- F3BD rejected a tracked copy, because two copies can differ. This copy is not tracked, a tool makes
  it, and the tool finds a difference.
- A link into `.claude/skills/` works only on a computer that has the link or the copy.

## Consequences

- Between two runs of the hook, Claude Code on Windows can read an older text of a skill.
- The workspace repository has no such hook. `poe setup` updates its copy.

## Evidence

- Windows 11, git 2.43.0, 2026-12-14, a test repository. With a junction: `git worktree remove` gave
  "Directory not empty" (exit 255) and left the folder, and after a checkout of the old commit, git
  refused the checkout back. With a copy, both passed. The last test of `test_link_skills.py` repeats
  the two steps.
- The Claude Code documentation names only `.claude/skills/` for the skills of a project
  (https://code.claude.com/docs/en/skills.md, read 2026-12-14).
- freemocap had 13 links into `.claude/skills/` in 6 entries that the link check passed (report of its
  session, 2026-12-14).

## Not repeated

- The symbolic link on Linux and macOS was not tested again for this entry.

## Alternatives rejected

- **A rule that tells an agent to delete the junction first.** An agent can miss it.

## Open work

See [open-work.md](../open-work.md).
