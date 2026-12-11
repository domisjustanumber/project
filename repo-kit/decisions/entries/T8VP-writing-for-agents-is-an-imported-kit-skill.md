# T8VP — writing-for-agents is an imported kit skill, kept as its upstream text and updated by a weekly PR

**Status:** accepted, 2026-12-11 (user, the six picks of the writing-for-agents task and the rounds of [ADR-F3BD](F3BD-the-kit-fits-the-workspace-layout-and-rules.md)).

## Decision

1. **The skill.** The kit gives the skill `writing-for-agents` of mattpocock/skills (MIT licence). Its
   files are kit file units in `root/.agents/skills/writing-for-agents/`: `SKILL.md`,
   `SKILL-MECHANICS.md`, `agents/openai.yaml`, `LICENSE` and `UPSTREAM.toml`. The first text is the
   release `v1.3.2`.
2. **An imported skill.** A skill that another repository writes is an imported skill. It is in
   `.agents/skills/<name>/`, as each other skill
   ([ADR-F3BD](F3BD-the-kit-fits-the-workspace-layout-and-rules.md)). Three things mark it: its
   `UPSTREAM.toml`, its row in the table of the block `skill-sources` of `.agents/skills/README.md`,
   and the check of `tools/upstream_skills.py`.
3. **No hand edit.** The files of an imported skill are the upstream text, byte for byte.
   `UPSTREAM.toml` gives the source, the release tag, its commit and the SHA-256 of each file.
   `tools/upstream_skills.py check` fails on a changed, a missing or an added file. The kit workflow
   `repo-kit.yml` runs it on the kit, and `tools/tests/test_upstream_skills.py` runs it in each repo.
   A fix goes to the source as a PR.
4. **The review step.** Before an agent adds or changes a skill, an `AGENTS.md` or a `CLAUDE.md`, it
   loads `writing-for-agents`. The description of the skill, the block `skills` and the skills table
   of `AGENTS.md`, step 2 of the skill `commit-files` and one line of the workspace `AGENTS.md` say so.
5. **STE.** The block `writing-rules` of `AGENTS.md` says that STE gives the words of a text and
   `writing-for-agents` gives its structure. The STE rule does not apply to an imported skill.
6. **Updates.** The workflow `.github/workflows/upstream-skills.yml` of freemocap/project runs each
   Monday. For each imported skill of the kit, `tools/upstream_skills.py update` takes the newest
   release tag `v<MAJOR>.<MINOR>.<PATCH>` that is at least 14 days old, the age of a pin of the kit.
   When the files of the skill changed, the workflow adds a change note, runs the kit checks, pushes
   the branch `agent/upstream-<name>-<tag>` and opens a PR. When they did not change, it does nothing.
   The user turns the workflow on, and that is the word of the user for its branch and its PR. A merge
   still needs the word of the user.

## Reason

- The user wants one copy of the skill that each agent uses when it changes a skill or an
  `AGENTS.md`, with the upstream changes as PRs.
- `SKILL.md` links `SKILL-MECHANICS.md` two times, so `tools/check_links.py` fails without it.
  `agents/openai.yaml` lets Codex show the skill.
- A hand edit makes each later update a merge. The hashes make a hand edit fail at once, and a fix
  upstream helps each user of the skill.
- The kit pins each tool to a release that is at least 14 days old. The same age applies here.
- The description of the skill already loads it in Claude Code and Codex. The `AGENTS.md` line and the
  `commit-files` step serve the other agents.

## Consequences

- A PR that the `GITHUB_TOKEN` opens starts no other workflow, so the workflow runs the checks itself.
  The setting "Allow GitHub Actions to create and approve pull requests" must be on
  ([open-work.md](../open-work.md)).
- GitHub runs a scheduled workflow only on the default branch, and it stops the schedule after 60 days
  with no activity in the repository.
- A repo takes a new text of the skill with the next kit version, through `tools/kit_sync.py pull`.

## Evidence

- The source: [mattpocock/skills at v1.3.2](https://github.com/mattpocock/skills/tree/d1478fcb140db0b93c0c8df17bcfd311844749d0/skills/productivity/writing-for-agents).
  On 2026-12-11 the folder was the same at `v1.3.2` and on `main`, and `update` printed
  `same v1.3.2`.
- A run of the workflow script against a local source with three tags (`tools/upstream_skills.py`,
  git 2.43.0, one run): it took the tag that was 40 days old, skipped the tag that was 1 day old, and
  opened one PR. A second run found the branch on the remote and opened no PR.

## Alternatives rejected

- **Dependabot.** It tracks a git submodule only: the whole repository, each commit, and no text
  that `kit_sync.py` can copy into a repo.
- **Renovate.** Its regex manager changes a version string only, and the hosted app does not write
  the new files. It is also an app of another company.
- **A hook for Claude Code.** It serves one agent only, and each contributor needs a settings file.
- **A copy of the skill in STE.** It is a hand edit, so each update becomes a merge.
- **A second copy at the root of freemocap/project.** Two copies can differ. The workspace
  `AGENTS.md` links the kit copy.

## Open work

[open-work.md](../open-work.md)
