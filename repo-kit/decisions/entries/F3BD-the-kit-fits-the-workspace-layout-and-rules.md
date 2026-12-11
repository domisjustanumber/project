# F3BD — The kit fits the layout and the rules of the freemocap/project workspace

**Status:** accepted, 2026-12-11 (user, four rounds of questions about the clashes between the kit and the workspace rules of freemocap/project).

Supersedes [KAX0](KAX0-the-kit-decision-log.md).

## Decision

1. **Layout.** The kit folder is `repo-kit/`. The files that a repo copies are in `repo-kit/root/`.
   The kit tests are in `repo-kit/tests/`, and the workflow is `.github/workflows/repo-kit.yml`.
   The decisions of the kit are in `repo-kit/decisions/`. `root/decisions/` stays the template log
   of a new repo, with only entry 0001. A move of the kit log needs a new entry that supersedes this
   one.
2. **Old layout.** `tools/kit_sync.py` reads a kit commit with the old layout
   (`agents-and-adr-process/` and `bootstrap/`) and a commit with the new layout. A repo copies the
   new `kit_sync.py` by hand one time, as the README section "Move a repo to the layout of kit 1.0.0"
   tells.
3. **Skills.** The skills are only in `.agents/skills/<name>/SKILL.md`. `.claude/skills` is a local
   link to that folder: a symbolic link, or a directory junction on Windows.
   `tools/link_skills.py` makes it, and a hook makes it after each checkout and merge. git ignores
   `.claude/`. The skills-link hook refuses a real `.claude/skills` folder. `poe setup` makes the link
   in the workspace.
4. **Where the kit is.** `kit_sync.py` uses a local kit checkout first: `--kit`, then the first
   folder above the repo with `repo-kit/manifest.toml`, then `kit` in `[sync]`. Else it fetches the
   kit repository (`url` in `[sync]`) into one cache for each system and takes its newest
   `kit-v<version>` tag. `propose` needs a local checkout.
5. **Versions in the sync.** `pull` writes the kit version into `[kit]` of `kit.toml`, prints the
   notes of each newer kit version from the kit `CHANGELOG.md`, and stops at a new major version until
   `--major`.
6. **The workspace rules win.** In the `repos/` folder of the workspace, the workspace rules win over
   the kit rules for git actions, worktrees, branch names, commit messages and the skill folder.
   The workspace skills `linear-checklist-task` and `multi-workstream-integration` give the plan, its
   approval and the reports. The kit skill `lanes-and-worktrees` gives the branches, the worktrees,
   the reviews and the merges, and outside the workspace it stands alone.
7. **The word of the user.** The coordinator shows the full checklist before the first lane. A
   branch create, a branch delete and each merge, also into the integration worktree, need the word of
   the user. One message can name a list.
8. **Worktrees.** In the workspace a worktree is `worktrees/<repo>-<subject>`. Else it is a sibling
   folder of the main folder. An agent branch starts with `agent/` when the repo gives no prefix. No
   branch name holds the name of an agent or a tool.
9. **Commit messages.** One plain English sentence, with no type prefix. A commit that takes a kit
   version names it.
10. **Kit changes.** The agent asks the user before `propose` writes into the kit, unless the task
    names that kit change.
11. **Chat history.** `tools/move_agent_history.py` points the chat history of Claude Code and Codex
    at a folder that moved. It shows the change first, and it makes a backup before `--write`.
    `poe organize` prints its command for each move.
12. **Citations in the workspace.** The workspace runs the kit `check_references.py` with `--root`
    and `--skip`, as `poe check-references`. The workspace has no copy of the checker.
13. **Not changed.** `plans/` and the STE writing rule stay as they are. The kit uses no Conventional
    Commits: change notes give the kind of a change.

## Reason

- The workspace of freemocap/project has its own rules for git, worktrees and skills. Two sets of
  rules that differ gave an agent no clear answer. The user chose the workspace rules.
- The old folder name told only who did the work. `repo-kit/` tells what the folder holds.
- One copy of each skill in `.agents/skills/` serves each agent. Claude Code needs `.claude/skills`,
  so a local link serves it without a second copy. Windows is the most common system, and a
  junction needs no administrator rights.
- With the cache and the release tags, a repo takes a tested kit version and needs no local checkout
  of freemocap/project.
- Claude Code and Codex find the history of a folder by its absolute path, so a moved folder loses
  its history without the tool.

## Consequences

- Each repo that took the kit before this change does the steps of the README section "Move a repo to
  the layout of kit 1.0.0".
- The skellytracker tool `tools/sync_bootstrap_kit.py` does not find the kit after the rename
  ([open-work.md](../open-work.md)).
- The first release `kit-v1.0.0` comes after this change merges.

## Alternatives rejected

- **A kit repository of its own.** Not now: the kit stays in freemocap/project.
- **A Python package of the kit, run with `uvx`.** Not now: the cache of release tags gives the same
  result with git only.
- **A tracked copy of each skill in `.claude/skills/`.** Two copies can differ.
- **A subfolder such as `.agents/skills/imported/` for skills from other sources.** Agents find a
  skill only one level down, so a nested skill is not found.
- **Conventional Commits.** The change notes already give the kind of each change, and the workspace
  rule is one plain sentence.

## Open work

[open-work.md](../open-work.md)
