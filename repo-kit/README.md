# Bootstrap a new repo: `AGENTS.md` and the decision log

This guide is for a coding agent that creates a new repo, or adds agent instructions and a decision
log to a repo that has none. It gives a procedure, the rules and their reasons, and a kit of files
to copy. The kit is in [`root/`](root/). Its folders have the layout of the new repo, so
each file goes to the same relative path.

The rules come from the skellytracker decision log: skellytracker ADR-2XW6 and the entries that it
restates. The kit has their final form. It does not have their history. A repo that uses the kit
takes the changes of the kit, and it gives its own changes back, with `tools/kit_sync.py`
([Sync a repo with the kit](#sync-a-repo-with-the-kit)). The decisions about the kit itself are in
its own log, [`decisions/`](decisions/README.md).

## What the kit gives

| Kit file | Copy to | Action |
|---|---|---|
| [`AGENTS.md`](root/AGENTS.md) | `AGENTS.md` | Fill in each `{{...}}` outside the kit blocks. Keep the marker lines. |
| [`CLAUDE.md`](root/CLAUDE.md) | `CLAUDE.md` | Copy. Its only content is `@AGENTS.md`. |
| [`decisions/README.md`](root/decisions/README.md) | the same path | Fill in each `{{...}}` outside the kit blocks. Keep the marker lines. |
| [`decisions/evidence.md`](root/decisions/evidence.md), [`decisions/historical.md`](root/decisions/historical.md), [`decisions/template.md`](root/decisions/template.md) | the same paths | Copy |
| [`decisions/open-work.md`](root/decisions/open-work.md) | the same path | Copy. It says that the repo does not track open work. |
| [`decisions/entries/0001-…`](root/decisions/entries/0001-decision-log-agents-md-and-private-data.md) | the same path | Fill in the date |
| [`kit.toml`](root/kit.toml) | `kit.toml` | Fill in `[values]` and the tables of the tools, for example the public contact address of the project in `allowed_emails` and the folders of the golden reference files in `golden_paths` |
| `tools/check_decision_log.py`, `tools/check_links.py`, `tools/check_private_data.py`, `tools/check_ai_attribution.py`, `tools/check_camera_media.py`, `tools/check_line_ends.py`, `tools/check_other_systems.py`, `tools/check_references.py`, `tools/test_references.py`, `tools/kit_sync.py`, `tools/kit_config.py`, `tools/check_ui_style.py`, `tools/ui_style_hook.py` | the same paths | Copy. The tools read the values of the repo from `kit.toml` with `kit_config.py`. |
| `tools/tests/conftest.py` and the `test_*.py` files | the same paths | Copy |
| [`certify-tree-rule.toml`](root/certify-tree-rule.toml), [`certify-tree-rule-cases.toml`](root/certify-tree-rule-cases.toml) | the same paths, in the repo root | For each repo whose code runs in a certify run: today skellytracker, skellycam, freemocap, skellyforge, skellysync, skellylogs, skellypings and the Blender add-on. The block `certify-tree-rule` is the shared part of the rule that tells which changed files make the tree of a certify report modified. The repo adds its own table `[repo]` below the block. The cases file holds the shared test cases of the rule. |
| [`CITATIONS.md`](root/CITATIONS.md) | `CITATIONS.md` | Copy. It gives the form of a citation marker and of a bibliography entry ([Citations](#citations)). Add `references.bib` in the repo root with the first source. |
| [`.agents/skills/commit-files/SKILL.md`](root/.agents/skills/commit-files/SKILL.md), [`.agents/skills/change-decision-log/SKILL.md`](root/.agents/skills/change-decision-log/SKILL.md), [`.agents/skills/change-decision-log/SIZE-LIMITS.md`](root/.agents/skills/change-decision-log/SIZE-LIMITS.md), [`.agents/skills/verify-on-other-systems/SKILL.md`](root/.agents/skills/verify-on-other-systems/SKILL.md), [`.agents/skills/kit-or-local/SKILL.md`](root/.agents/skills/kit-or-local/SKILL.md), [`.agents/skills/lanes-and-worktrees/SKILL.md`](root/.agents/skills/lanes-and-worktrees/SKILL.md), [`.agents/skills/ui-style-system/SKILL.md`](root/.agents/skills/ui-style-system/SKILL.md) | the same paths | Copy. The first `pull` fills in their placeholders from `kit.toml`. |
| [`.agents/skills/README.md`](root/.agents/skills/README.md) | the same path | Copy. Add a row for each local skill below the kit block. |
| [`.agents/skills/writing-for-agents/`](root/.agents/skills/writing-for-agents/SKILL.md): `SKILL.md`, `SKILL-MECHANICS.md`, `agents/openai.yaml`, `LICENSE`, `UPSTREAM.toml` | the same paths | Copy. Do not edit them: they are the text of mattpocock/skills at the tag of `UPSTREAM.toml` ([Imported skills](#imported-skills)). |
| `tools/upstream_skills.py` | the same path | Copy. It checks each imported skill and takes a new release of it. |
| `.pre-commit-config.yaml`, `.gitleaks.toml`, `.gitattributes` | the same paths | Copy. If the repo has a `.gitattributes`, put the kit block first in it. |
| `.github/workflows/secrets.yml`, `.github/workflows/doc-checks.yml` | the same paths | Copy. The first `pull` fills in their placeholders from `kit.toml`. |
| [`gitignore-additions.txt`](root/gitignore-additions.txt) | `.gitignore` | Append the lines, also the marker lines. Do not copy the file as `.gitignore`. |
| [`module/`](module/AGENTS.md): `AGENTS.md`, `CLAUDE.md`, `decisions/README.md`, `decisions/historical.md`, `decisions/open-work.md` | each module folder, for example `freemocap/` | Only for a repo with modules ([Modules and logs](#modules-and-logs)). Fill in each `{{...}}`. |
| [`research/`](research/AGENTS.md): `AGENTS.md`, `README.md`, `references.bib` | `research/` | Copy, then add the module template ([The research module](#the-research-module)) |

The module template is in [`module/`](module/), and the research template is in
[`research/`](research/), not in `root/`, because they go into a module folder, not into the
repo root.

The tools use only the Python standard library and the git CLI. They need Python 3.13 or
later. They count the decision log, check the links, scan the tracked files, check the commit
message for AI attribution, refuse camera recordings and camera frames, refuse CRLF line ends, check the citation markers
and the bibliography files, and sync the kit text. Their tests run
with `pytest`. [`manifest.toml`](manifest.toml) lists the kit text that `tools/kit_sync.py` syncs.

## Procedure

### Step 1: Ask the user

Ask these questions before you copy a file. Stop until the user answers. Use the default only when
the user tells you to.

1. Is the repo public now, or can it become public? Default: yes. The private-data rule applies in
   both cases.
2. Which branch do PRs target? Default: `main`. The templates call it `{{DEFAULT_BRANCH}}`. In
   `kit.toml`, the value `DEFAULT_BRANCH_TEXT` gives it as Markdown text for the kit blocks, for
   example `` `main` `` or ``upstream `development` ``, and `target_branch` gives the bare name.
3. Which kinds of change go in separate PRs? Default: code, docs and CI.
4. Which documents are normative, in addition to `AGENTS.md` and the skills? Examples: a spec, a
   contract file, an API reference. An entry is absorbed only when a normative document states all
   of its rules. The answer is the value `NORMATIVE_DOCS` in `kit.toml`, or `none`.
5. Does a sibling repo use the same decision-log rules? If yes, follow
   [Repos that share the rules](#repos-that-share-the-rules).
6. Must the docs use ASD-STE100 Simplified Technical English? Default: yes. If no, delete the STE
   rule (the writing-rules block and its marker lines) from `AGENTS.md`, and put
   `AGENTS.md#writing-rules` in `skip` of `kit.toml`.
7. May the agent push to a remote without asking each time? Default: no.
8. Does the repo have modules, for example `freemocap/` and `freemocap-ui/`? Default: no. A module is
   a folder with its own `AGENTS.md`. The kit also gives each module a decision log. A yes is the
   approval of the user for each of these module logs ([Modules and logs](#modules-and-logs)).

### Step 2: Copy the files

Copy each file of the table above. Keep the dot files: `.pre-commit-config.yaml`, `.gitleaks.toml`,
`.agents/` and `.github/`. With a local checkout of freemocap/project in `../project`, for example:

```sh
KIT=../project/repo-kit/root
cp -r "$KIT"/. .
rm gitignore-additions.txt
cat "$KIT/gitignore-additions.txt" >> .gitignore
python tools/link_skills.py
```

`tools/link_skills.py` makes `.claude/skills` a symbolic link to `.agents/skills`. When Windows refuses
the link, it makes a copy ([ADR-1T7E](decisions/entries/1T7E-claude-skills-is-a-copy-when-windows-refuses-the-link.md)). git does not track `.claude/skills`. After
`uv run pre-commit install`, the hook `skills-link` makes it in each new clone and worktree, and
updates the copy at each commit, checkout and merge. Edit a skill only in `.agents/skills`.

Read each copied file before you change it.

If the repo has modules (question 8), do these steps for each module, for example `freemocap/`:

1. Copy the module template into the module folder. `cp -n` keeps a file that is already there.

   ```sh
   cp -rn "$KIT/../module/." freemocap/
   ```

2. Change each code span that holds `{{ROOT}}` to a relative link, so that `tools/check_links.py`
   checks it. Then replace `{{ROOT}}` with the relative path from the module folder to the repo
   root, for example `../`. Use the same value in all module files: the files in `decisions/`
   already have one more `../`. Then replace `{{MODULE}}` with the folder name. For example, in
   `freemocap/AGENTS.md`, `` `{{ROOT}}decisions/README.md#rules` `` becomes
   `[root Rules](../decisions/README.md#rules)`.
3. Replace `{{MODULE_RULES}}` with the rules that apply only to the module. Move these rules out of
   the root `AGENTS.md`.
4. If the module already had an `AGENTS.md`, merge the kit text into it by hand. The `CLAUDE.md` of
   the module must contain only `@AGENTS.md`.
5. Add the folder of the module log to `module_logs` in the table `[check_decision_log]` of
   `kit.toml`, for example `module_logs = ["freemocap/decisions", "freemocap-ui/decisions"]`.
6. Fill in the `{{MODULE}}/` row of the table in section 1 of the root `AGENTS.md`, with one row for
   each module.

If the repo has no modules, delete the `{{MODULE}}/` row of that table.

Make the research module `research/` in the same way, as
[The research module](#the-research-module) tells.

### Step 3: Fill in the placeholders

Each `{{NAME}}` is a placeholder. Put the value of each placeholder of a kit block or a kit file in
`[values]` of `kit.toml`. Set `target_branch` in the table `[check_decision_log]` to the branch that
PRs target (question 2). `--new` uses it to rank entry IDs. Then run:

```sh
python tools/kit_sync.py pull --kit ../project
```

`--kit` takes the kit from the same checkout that you copied the files from. Later pulls need no
local checkout ([Commands](#commands)).

It fills in the placeholders of the kit blocks and the kit files, and it writes the kit commit into
`kit.toml`. Keep the lines `<!-- kit:<name> -->` and `<!-- /kit -->`: the sync needs them.

Each repo uses LF line ends on each system. After the block of `.gitattributes` is in the repo,
run `git add --renormalize .` one time, and commit the result by itself. In a repo whose index
holds only LF, the commit has no change. A worktree that git wrote before the rule keeps its CRLF
files, and on Windows `git status` then shows them as modified with an empty diff. Run
`uv run python tools/check_line_ends.py --refresh` in each clean worktree. It writes each CRLF
file again with LF. It refuses when a tracked file has a change, and when a file it would write is
marked assume-unchanged or skip-worktree, so it cannot delete work. Do not use `git reset --hard`
for this.

Replace each other placeholder with the answer of the user or with project facts. When such a
placeholder is a rule that does not apply, delete the full line. Then run:

```sh
grep -rn "{{" AGENTS.md CLAUDE.md decisions/ tools/ .github/ .agents/
```

For a repo with modules, add the `AGENTS.md`, the `CLAUDE.md` and the `decisions/` folder of each
module to the command, for example:

```sh
grep -rn "{{" AGENTS.md CLAUDE.md decisions/ tools/ \
  freemocap/AGENTS.md freemocap/CLAUDE.md freemocap/decisions/ \
  freemocap-ui/AGENTS.md freemocap-ui/CLAUDE.md freemocap-ui/decisions/
```

The commands must find nothing.

### Step 4: Add the tools to the project

For a Python project with `uv`, add this to `pyproject.toml`, and run `uv sync`:

```toml
[dependency-groups]
dev = ["pytest", "pre-commit==<version>"]

[tool.pytest.ini_options]
testpaths = ["tools/tests"]   # add the other test folders of the project
```

Pin `pre-commit` to a release that is at least 14 days old. Check the date on PyPI. For a project
that does not use Python, install Python 3.13 or later and `pytest` for the doc checks only. Then
change each `uv run` command in `AGENTS.md`, `.pre-commit-config.yaml` and `doc-checks.yml`. A
change in a kit block or a kit file is a local change: put the unit ID in `skip` of `kit.toml`, or
propose a kit change.

### Step 5: Check

Run each command. Each one must pass.

```sh
uv run pytest tools/tests
uv run python tools/check_decision_log.py
uv run python tools/check_decision_log.py --new
uv run python tools/check_private_data.py
uv run python tools/check_camera_media.py --all
uv run python tools/kit_sync.py check
uv run python tools/check_line_ends.py
uv run python tools/check_other_systems.py --all
uv run pre-commit install
uv run pre-commit run --all-files
uv run pre-commit run --hook-stage pre-push --all-files
git check-ignore -v plans/x .private-terms .claude/settings.local.json
```

The first `pre-commit` run downloads Go to build `gitleaks`. This can take some minutes.

`pre-commit install` writes the hooks into the hooks folder of the clone. All worktrees of a clone
share that folder. A clone with many worktrees can track hook scripts in `.githooks/` that run
`pre-commit run --hook-stage <stage>`. Then each worktree that takes them runs
`git config extensions.worktreeConfig true` and `git config --worktree core.hooksPath .githooks`
(skellycam ADR-NMM1).

### Step 6: Tell the user about the GitHub settings

These settings are outside the repo. Tell the user. Change them only with the approval of the user.

- **Secret scanning and push protection.** Repo, Settings, Advanced Security. They are free for a
  public repo. A private repo does not get them free. Turn them on the day the repo becomes public.
  An organization repo needs an organization admin.
- **A private commit email.** GitHub, Settings, Emails: "Keep my email addresses private". Then set
  `git config --global user.email` to the `noreply` address that the page shows.
- **"Block command line pushes that expose my email".** Turn it on only after each open branch is
  merged. A rebase makes new commits that keep the old author email, and GitHub then rejects the
  force-push.
- **Optional: required checks on up-to-date branches.** A branch rule on `{{DEFAULT_BRANCH}}` can
  require the doc checks, and require each branch to be up to date before the merge. This needs a
  public repo or a paid plan. Without it, three things find a duplicate entry number: the conflict
  in the index, the PR check after the conflict is resolved, and the push check on
  `{{DEFAULT_BRANCH}}`.
  Use a merge queue only in a repo that an organization owns. `doc-checks.yml` has a `merge_group:`
  trigger for it.

### Step 7: Commit and stop

Put the kit in one commit, in one docs PR. Do not push without the approval of the user.

## How to write `AGENTS.md`

- **One file.** The root `AGENTS.md` is the instructions file for all agents. A module adds its own
  `AGENTS.md` ([Modules and logs](#modules-and-logs)). Each `CLAUDE.md` only imports the `AGENTS.md`
  in its folder. Two instruction files for one folder go out of date in different ways and then
  disagree.
- **Instructions only.** Write what an agent must do. Do not write a dated status ("On 2026-10-22,
  the workflow fails"). Put a dated fact in an entry.
- **Short reasons.** Give the reason of a rule in its decision entry. Link to the entry from
  `AGENTS.md`.
- **One instruction in each sentence.** Use "must" for a requirement.
- **Sections.** Keep the eight sections of the root template. Add project sections after section 4.
  Do not renumber a section: other files link to its anchor.
- **Skills.** Put a long procedure in a skill (`.agents/skills/<skill>/SKILL.md`). An agent loads it
  only for its task. `AGENTS.md` lists each skill and when to use it.
- **Structure.** The skill `writing-for-agents` gives the structure of a text for an agent: the
  description of a skill, the pointers to other files and what an agent loads each time. STE gives
  the words. Load it before you add or change a skill or an `AGENTS.md`.
- **Permission summaries.** Before a tool call that needs permission, the agent writes one line that
  tells what the call does and what it changes.

## How to run the decision log

### When to write an entry

- Write one entry for each decision or measurement that code, a document or a later task depends
  on.
- Write it in the same PR as the change that applies it.
- Do not write an entry for a fact that the code or the git history already shows.

### Status and tables

The index (`README.md`) has the Active and Proposed tables. `evidence.md` has the Evidence table,
`historical.md` has the Historical table, and `template.md` has the entry template. An agent reads the index
and the Active entries that apply to its task. These files are the read path. It scans the rows of
`evidence.md` before it makes a measurement. It loads the skill `change-decision-log` before it
changes a log. It reads a Proposed entry only for work in its
section, and a Historical entry only to find the reason for a decision.

| Table | File | Status forms |
|---|---|---|
| Active | `README.md` | `accepted` |
| Evidence | `evidence.md` | `evidence`. The file and its entries are not in the read path. |
| Proposed | `README.md` | `proposed`. The row also has a Section cell: an ID in backticks, or `none`. |
| Historical | `historical.md` | `evidence; used by XXXX`, `evidence; replaced by XXXX`, `rejected`, `superseded by XXXX`, `absorbed into <path>#<anchor>`, `done` |

`done` is for an accepted entry that records a one-off action, with no rule that stays.

In skellytracker, the `proposed` entries held more than a third of the read path. One batch of
proposals added about 76,000 characters. A `proposed` entry is not a rule yet, so it is off the read
path. A table of old proposals ("Deferred") is not necessary when no proposal is on the read path.

The Status cell has only the status form. Free text in that cell grows. In OpenMMLab-Exporter, one
cell named five other entries.

### Edits

- A `proposed` entry can change until the user decides it.
- The body of a decided entry changes only for a link repair, a typo fix, a redaction, or a change of
  ID with the repair of its citations. Each edit adds a dated `_Edited_` line.
- A status line can change. Write the date and the PR. An absorbed entry can also change to
  `superseded by XXXX` when a new entry changes one of its rules.

### IDs and parallel work

Two branches or worktrees can read the same index and take the same next number. The file names
differ, so git shows no conflict. In OpenMMLab-Exporter, two different entries had the number 0040,
and three entries had the number 0041. A renumber then moved seven entries. So an entry gets a
random ID, not the next number.

- An ID has 4 characters from `0123456789ABCDEFGHJKMNPQRSTVWXYZ` (Crockford base32, upper case). A
  new ID has at least one digit and at least one letter, in any position. An upper-case ID with a
  digit does not look like a word in prose, in `git log` or in a PR title. The tool compares IDs
  without case. The kit entry 0001 keeps its number. Do not make a new all-digit ID.
- Before you add an entry, run `git fetch` when you can. Then run
  `uv run python tools/check_decision_log.py --new`. It prints `new: XXXX`, a random ID that is not
  in this tree, in another worktree or on a local or remote-tracking branch. Give the entry that ID.
  Create its file immediately.
- Put the index row at the end of the table for its status. Then two parallel entries make a git
  conflict in the index. The index order is the order of addition.
- The pre-push hook runs `--collisions` before each push. `--collisions` is `--new` without the
  `new:` line. It prints `keep:` or `re-ID:` for each entry of this tree whose ID a different file
  has. Both sides get the same verdict: an entry on `TARGET_BRANCH` wins,
  then an entry on a remote-tracking branch, then the entry whose first commit has the earlier author
  date, then the file name that sorts first. An uncommitted file loses. The command exits 1 when it
  prints a `re-ID:` line, and the hook then stops the push.
  `.pre-commit-config.yaml` sets `default_install_hook_types: [pre-commit, commit-msg, pre-push]`
  and `default_stages: [pre-commit]`. Without `default_stages`, the commit hooks also run on each
  push.
- Refs that are merged into `HEAD`, the upstream and push refs of the current branch, and local
  branches under `backup/` are not collisions. A file whose slug an entry of this tree has under a
  different ID is an old name of that entry, not a collision.
- A change of ID is the fourth allowed edit. The entry gets `_Edited YYYY-MM-DD (#PR): re-ID from XXXX._`
  when it is already on the target branch. Each repaired entry on the target branch gets a
  `citation repair` line. An ID that an entry had on the target branch never goes to a different
  entry.
- `--new` runs 5 git processes for any number of refs, and one more when it finds a collision. The
  normal check reads only the files. It fails on a file name with an ID that is not valid, on two
  files or two index rows with one ID, on a link text that does not match its file, on a heading that
  does not match its file name, and on a `superseded by XXXX` cell that does not match the link in the
  status line.

### Supersession and consolidation

- A new entry that changes an old decision restates each rule that stays. Then it supersedes the old
  entry in full.
- A link to a heading of a normative document can restate a rule, when that heading states the rule.
  Some absorbed entries are larger than the entry limit, so a full restatement cannot pass the check.
  A later entry can change the text under that heading. It cites itself at the heading, and it does
  not supersede the linking entry. A later entry that changes a rule that the linking entry states in
  its own text supersedes the linking entry in full.
- Do not supersede a part of an entry. OpenMMLab-Exporter had nine partly superseded entries. It
  needed six consolidation entries to repair them.
- A consolidation entry states the rules that stay from a group of entries and supersedes them. It
  changes no decision. Write one when the read-path limit fails.

### Absorption

An accepted entry is absorbed when a normative document states all of its rules. The entry then goes
to Historical, and the document is the source of the rules. Decide at the start which documents are
normative (Step 1, question 4). In the first review in skellytracker, only 2 of 15 entries were
absorbed, because many rules were only in a guide that was not normative. The Rules of the log
`README.md` and `template.md` are also normative, so an entry about the log rules can be absorbed
into them.

### Limits

`tools/check_decision_log.py` checks these limits and prints a warning at 80%.

| Limit | Characters |
|---|---|
| Index (`README.md`) | 14,000 (`index_limit` in `kit.toml`) |
| Each entry, without its status paragraph | 6,000 |
| Read path | 220,000 (`read_path_limit` in `kit.toml`) |

About 4 characters make one token. Put long evidence in a tracked file next to the entry, and link
to it. Put the script that produced a measurement in `scripts/` of the log that holds its entry.
Name the script in the Evidence section. Then a reader can run the measurement again. A PR that
raises a limit must add an entry. To start the log in a repo that already has long entries, set
`last_unlimited_entry` in `kit.toml` to the highest old entry number.

### Open work

A log does not hold open work. Each contributor keeps their own list, outside the repo
([ADR-E69V](decisions/entries/E69V-each-contributor-keeps-their-own-list-of-open-work.md)). A skill or a personal instruction of the contributor
tells the agent where the list is. `open-work.md` stays as a short text, because older entries link to it.
`tools/check_decision_log.py` warns when it holds an item. To move the items of a repo:

1. Check each item against the code. Leave out the items that are done.
2. Move a fact about the present code to the document that owns it.
3. Show the user the list. After the user agrees, add the items to the list of the user, and read them back.
4. Then replace each `open-work.md` with the kit text, and repair each link to one of its headings.

### Citations

- Link a tracked file with a relative link.
- Cite a commit, or the code of another repo, with a GitHub permalink that pins a full SHA on the
  default branch of that repo. A short SHA can become ambiguous. A force-push can remove a commit
  that is not on a default branch.
- Do not cite or link `plans/`.
- Cite an entry as a Markdown link with `ADR-<ID>` as the link text. This applies to each text that
  an agent writes: tracked files, plans, PR bodies and replies to the user. In a reply or a plan,
  the path is relative to the repo root or to the file. A bare 4-character ID is not clear in plain
  text, and a reader cannot open it.
- Write the repo name before the entry ID of another repo, for example "skellytracker ADR-0028".
  When that entry is on the default branch of its repo, also link it with a full-SHA permalink.
- `git log` shows no links. Commit subjects end with `(ADR-<ID>)`. A commit body writes `ADR-<ID>`
  with no link.
- Cite an external document, for example a paper, a vendor page, a docs page, a README, a licence
  or a model card, with a citation marker and an entry in a bibliography file.
  [`CITATIONS.md`](root/CITATIONS.md) gives the form of a marker and of an entry. A measurement
  stays in a decision entry with its script. The block `sources` of `AGENTS.md` gives these rules. A
  marker and an entry hold the metadata and the scope of the review, which a bare URL does not.
- `references.bib` of the repo root and each decision log outside `research/` hold only the source
  of a published or decided thing. The sources of research-only work are in
  `research/references.bib` ([The research module](#the-research-module)).
- `tools/check_references.py` checks the root `references.bib`, and walks the file system for
  markers with no entry. `skipped_folders` in `[check_references]` of `kit.toml` gives the folder
  names that the walk also skips, for example `plans` and `research`.
  `tools/tests/test_references_repo.py` checks the markers of the tracked files against the two
  files. The tool and its tests come from the copy in the root of freemocap/project.

### Modules and logs

A repo can have modules, for example a server in `freemocap/` and a UI in `freemocap-ui/`. Each
module has its own `AGENTS.md` and its own decision log in `<module>/decisions/`. The root log in
`decisions/` holds the Rules, the template and each decision that is not for one module only
(skellytracker ADR-GN3D).

- **Reason.** A task in one module does not load the decisions of the other modules. A UI task does
  not load the server decisions. The agent reads the root log and the log of its module.
- **Placement.** An entry goes in the log of a module only when each file that its Decision section
  names or changes is in that module. All other entries go in the root log. When you cannot decide,
  use the root log.
- **A fixed list.** `module_logs` in `kit.toml` lists each module log. The tool does not search for
  logs, so a test copy of a log does not become a log. A new module log needs the approval of the
  user. The PR that adds a module log adds its folder to `module_logs`.
- **Research.** Each repo has the module `research/` with its own log
  ([The research module](#the-research-module)).
- **One ID space.** An ID is unique in all logs of the repo. A citation needs no module name, and an
  entry can move to a different log with no change of ID.
- **Limits.** The limits of the index and an entry apply to each file. The read-path
  limit applies to the total of all logs.
- **Tools and scripts.** A tool is code that the repo runs in its normal work. Each tool is in the
  root `tools/`. This also applies when only one module uses it. The one exception is a tool that
  imports the product: it is in the product package. A script made the evidence for an
  entry, or did a one-off job that the entry records. It is in `scripts/` of the log that holds its
  entry (skellytracker ADR-EY8R).
- **Packages.** A module that is also a package can ship its `decisions/` folder in the wheel or the
  package. Check the build config. Exclude the folder when the package must not contain it.
- **Older kit copies.** A repo that copied an older kit keeps its log where it is. This guide does
  not migrate it. A move of that log needs an entry and a PR in that repo. The current
  `check_decision_log.py` needs the entry files in `<log>/entries/`. A repo that copies it moves
  its entries in the same PR, or keeps its older tool.

### The research module

In each repo, `research/` is a module. It holds the research notes, their sources in
`research/references.bib`, its own `AGENTS.md` and its own decision log `research/decisions/`. The
block `sources` of `AGENTS.md` gives this rule. It is the approval of this module log.

- **Reason.** A task that reads the decisions does not load the research. A source that only
  research uses stays out of the root `references.bib`, so a reader can tell a decided source from a
  lead. When the work of a note is decided, its sources move to the root file with the decision
  entry.
- **Make it.** Copy the research template first, then the module template. `cp -n` keeps the
  research `AGENTS.md`:

  ```sh
  cp -rn "$KIT/../research/." research/
  cp -rn "$KIT/../module/." research/
  ```

  Then do steps 2 and 5 of the module steps of [Step 2](#step-2-copy-the-files), with `research` as
  the module name. The research `AGENTS.md` already holds the rules of a note, and section 1 of
  `AGENTS.md` already has its row.
- **Repo text.** The copied files are repo text, as for the module template. The sync does not change
  them.
- **A repo that takes the rule with `pull`.** Before the pull, add the two marker lines of the block
  `sources` at the end of section 5 of `AGENTS.md`, and the table `[check_references]` to `kit.toml`.
  Make `research/` in the same PR. Move each existing research note and its sources into it.

### Repos that share the rules

Each repo keeps its own copy of the rules and of the tools. Do not import a file, a test or a tool
from another repo: a change in one repo then makes a test of the other repo fail. A change of the
rules needs one PR in each repo. Cite the mirror entry of the other repo with the repo name and
`ADR-<ID>`, as section 5 of `AGENTS.md` gives.

## Private data

The rule is in section 8 of [`AGENTS.md`](root/AGENTS.md#8-private-data). Four tools enforce
it:

- `tools/check_private_data.py` finds user-folder paths, email addresses, private IP addresses,
  tokens and the terms of the untracked file `.private-terms`. It skips lock files, because they
  hold four-part versions that look like IP addresses, and Adobe Illustrator files. The pre-commit
  hook checks only the files of the commit. The doc test and CI check each file. `allowed_lines` in
  `kit.toml` allows a reviewed line by its path, its line number and the SHA-256 of its text.
- `tools/check_camera_media.py` refuses a camera recording or a camera frame in the files of a
  commit, by its extension and by its first bytes. The one exception is a golden reference file:
  its path starts with an item of `golden_paths` in `kit.toml`. `--all` lists the tracked files that the rule
  refuses. The [`commit-files`](root/.agents/skills/commit-files/SKILL.md) skill gives the
  steps before a commit.
- The `gitleaks` pre-commit hook scans each commit before it is made.
- The `secrets.yml` workflow scans the history on each push. It downloads the pinned `gitleaks`
  binary and checks its SHA-256. Do not use `gitleaks-action`: it needs a license key for an
  organization repo.

Before a private repo becomes public, scan all of its history:

```sh
gitleaks git --log-opts="--all" --redact .
```

## When to add a test

Each test checks one named claim. Add a test in these cases:

- a bug fix, or a review finding that shows a defect: write the regression test first;
- a validation rule of a spec or a contract: one test for each rule ID that checks the rejection;
- a new component, model or config file: the tests that its kind needs, in the same PR;
- a new tool or check: its tests in the same PR;
- a known defect that waits for later work: a strict `xfail` test, if the rules of the project allow
  it, so that the fix makes the test pass;
- a decision rule or a "Not repeated" pitfall: only when code or a tool can check it.

Do not use a coverage percentage as a trigger or a gate. Report it. Give each CI job a
`timeout-minutes`, so that a hang does not run for hours.

## Lessons from skellytracker and OpenMMLab-Exporter

These pitfalls are already found. Do not repeat them.

- Git ignores `plans/` only from the commit that adds the rule. Files that were committed before
  that stay in the history. Add the ignore rule in the first commit.
- Agents paste command output into entries. The output can hold user paths, host names and
  environment values. The private-data check finds most of them.
- A tracked list of private terms publishes the terms. Keep `.private-terms` untracked.
- A per-entry warning at 80% is noise. A decided entry cannot become shorter. The tool warns only for
  the index and the read path.
- An index limit of 10,000 characters was too small: an index with about 30 rows, its rules and its
  template already has 10,000. The limit is 14,000. The Historical rows and the template are now in
  their own files, off the read path.
- A dated status line in `AGENTS.md` said that a PR was open after it was merged.
- A rule for a "gap record" that a later proposal extends with a second entry made chains of
  entries. The kit lets a `proposed` entry change instead.
- The newest release of a tool can be too new to trust. Pin versions that are at least 14 days old.

## Sync a repo with the kit

A repo that uses the kit takes each change of the kit. It also gives its own changes of the kit text
back to the kit. `tools/kit_sync.py` does both. The kit tools read the values of the repo from
`kit.toml`, so each kit tool is the same file in each repo.

A repo takes a released kit version, `kit-v<version>`, from the cache of `tools/kit_sync.py`. It
needs no local checkout of this repository for that. To change the kit, work in a local checkout:
`pull` and `propose` then use its HEAD.

### Kit text and repo text

[`manifest.toml`](manifest.toml) lists the kit text. Each item is a unit:

- **A file unit** is a file that is the same in each repo, for example `tools/check_links.py`. Its
  ID is its path.
- **A block unit** is the text between the lines `<!-- kit:<name> -->` and `<!-- /kit -->` of a
  file, or between `# kit:<name>` and `# /kit` in a YAML, TOML or ignore file. Its ID is
  `<path>#<name>`, for example `AGENTS.md#private-data`. Keep the marker lines in the repo.
- All other text is repo text. The sync does not change it. Put a rule that only one repo needs in
  repo text, after the block, not in the block.
- Step 2 copies the other kit files one time: `CLAUDE.md`, `decisions/open-work.md`, the entry
  0001 and the module templates. Then they are repo text. A repo can delete `CLAUDE.md`, or not
  track it.
- The kit text cites no entry of a repo, only the kit entry 0001, as `(decision 0001)` in a tool.
  `propose` refuses a new citation. The link from `AGENTS.md` to the entry that gives the rules of
  the log, of `plans/` and of private data is the placeholder `{{RULES_ENTRY_LINK}}`, so each repo
  links its own entry.
  A repo cites its own entry for a kit rule in repo text, after the block.

A value of a repo in a unit is a placeholder `{{NAME}}` in the kit. `[values]` of `kit.toml` gives
the value, in one line of text.

### `kit.toml`

`kit.toml` is in the repo root. The repo owns it, except the table `[kit]` at its end.

| Table | Content |
|---|---|
| `[sync]` | `adopt`: only these unit IDs (default: all units). `skip`: the unit IDs that the repo does not take. A repo with no certify self-test can skip the other-systems rule: `AGENTS.md#other-systems`, `.pre-commit-config.yaml#other-systems-hook`, `tools/check_other_systems.py`, `tools/tests/test_other_systems.py` and `.agents/skills/verify-on-other-systems/SKILL.md`. A repo whose code runs in no certify run also skips the tree rule of certify: `certify-tree-rule.toml#certify-tree-rule` and `certify-tree-rule-cases.toml`. A repo that writes and reads no file of a spec of `skellyspecs` skips the file format rule: `AGENTS.md#file-formats`. A repo with no UI skips the UI style unit: `AGENTS.md#ui-style`, `.pre-commit-config.yaml#ui-style-hook`, `tools/check_ui_style.py`, `tools/ui_style_hook.py`, `tools/tests/test_check_ui_style.py` and `.agents/skills/ui-style-system/SKILL.md`. A repo with no version of its own skips the release units: `AGENTS.md#versions`, `towncrier.toml`, `.github/workflows/versions.yml`, `.agents/skills/add-change-note/SKILL.md` and `.agents/skills/release-version/SKILL.md`. It keeps `tools/release.py`, because the hook block `local-hooks` runs its check. A repo whose own git hooks use `post-checkout` or `post-merge` takes each block, but leaves the two names out of `default_install_hook_types`. Its hook `skills-link` then runs only at a commit. `kit`: the path of a local kit checkout. `url`: the kit repository, default `https://github.com/freemocap/project`. |
| `[values]` | The value of each placeholder |
| `[check_decision_log]`, `[check_private_data]`, `[check_links]`, `[check_references]`, `[check_camera_media]`, `[check_other_systems]`, `[check_ui_style]`, `[versioning]` | The values of each tool. The docstring of the tool lists them. Keep each table, also when it is empty: `tools/kit_config.py` stops a tool when its table is missing, when a key is unknown, or when a value has the wrong type. The default of `golden_paths` allows no golden file. |
| `[kit]` | `pull` and `propose` write it: the kit commit and its kit version, the SHA-256 of `[values]` and of the filled text of each unit at that commit, and each local change that waits for the kit. Do not edit it. |

### Commands

Run them in the repo root. The tool reads the kit from one of two places:

- **A local checkout.** `--kit PATH`, then the first folder above the repo that holds
  `repo-kit/manifest.toml`, then `kit` in `[sync]`. A repo in the `repos/` folder of this
  repository finds this repository. `pull` takes its HEAD. Use a local checkout to change the kit.
- **The cache.** With no local checkout, `pull` fetches the kit repository (`url` in `[sync]`) into
  one bare clone for each system, and takes its newest release tag `kit-v<version>`. Before the
  first release it takes the HEAD of the default branch and says so.

- `uv run python tools/kit_sync.py check` needs no kit checkout. The doc test
  `tools/tests/test_kit_sync.py` runs it, so CI runs it. It fails when the text of a unit is not
  the kit text of the commit in `kit.toml`, and is not a change that waits for the kit. A local run
  with a kit checkout also prints a note when the kit has a newer text. `check --online` fetches the
  cache and notes a newer release. The note does not fail.
- `uv run python tools/kit_sync.py pull [REF]` takes the kit at REF, a tag or a commit. The default
  is the HEAD of a local checkout, or the newest release tag of the cache. `pull` prints the notes of
  each kit version after the version in `kit.toml`. It stops at a new major version: read the notes,
  then give `--major`. For each unit, the tool compares the kit text of the commit in `kit.toml`, the kit
  text at SHA and the local text. It writes the kit text where the local text did not change. It
  keeps a local change where the kit did not change. It refuses when both changed, and when a unit
  that has no hash differs from the kit. A copy of the kit file with its placeholders not filled in
  is not a change. A refusal prints the difference and writes nothing. `--replace UNIT` writes the
  kit text over the local text of that unit.
- `uv run python tools/kit_sync.py propose [UNIT ...]` writes each local change into the working tree
  of a local kit checkout, with each value changed back to its placeholder. It does not use the
  cache. It never commits and never pushes. It refuses when the kit HEAD changed the unit after the commit in `kit.toml`. Then run
  `pull` first. A value in a changed line becomes its placeholder only when the same line of the kit
  text has that placeholder at that place. In each other case the tool refuses. Then give
  `--fill NAME` (a placeholder) or `--literal NAME` (text). `--new UNIT` adds a new unit to the
  manifest. For a new block, first put its two marker lines into the kit file where the block goes.

### The path of a change

1. A decision entry in the repo where the change comes up.
2. The change of the kit text in that repo, then `propose`. `check` passes there, because the change
   waits for the kit.
3. A PR to freemocap/project with the changed kit files. Its commit subject cites the entry, for
   example `(skellycam ADR-K9B7)`. The user reviews it.
4. `pull` in each repo that uses the kit. The body of that commit gives the kit commit. In the repo
   of step 1, `pull` changes no text and removes the waiting change from `kit.toml`.

### Merge a branch from before the sync

A branch that started before the repo took the kit has the old layout. When you merge it:

- Put each new Evidence row in `decisions/evidence.md`, not in the index.
- Put each new rule of the log outside the kit blocks, or propose it to the kit.
- A change of a kit file or a kit block needs an entry, and then `propose`, or the unit ID in
  `skip` of `kit.toml`.
- Run `uv run python tools/kit_sync.py check`. It must pass.

### Move a repo to the layout of kit 1.0.0

Before kit 1.0.0, the kit folder was `agents-and-adr-process/`, the copied files were in
`bootstrap/`, and the skills were in `.claude/skills/`. Do these steps one time in each repo that
took the kit before that change. Do them on a new branch, with a decision entry, and commit each step.

1. Copy the new `tools/kit_sync.py` by hand. The old tool looks for `agents-and-adr-process/` and
   does not find the kit. Take the file from a local checkout, for example
   `cp ../project/repo-kit/root/tools/kit_sync.py tools/`. The old tool gives no sign that it is out
   of date: its `check` still passes.
2. Run `uv run python tools/kit_sync.py check` with the old kit values. When it passes, the kit text has
   no local edit that `--replace` can lose.
3. Move the skills before the pull: `git mv .claude/skills .agents/skills`. Copy
   `.agents/skills/README.md` from the kit. The pull refuses when the file of a skill block is missing.
4. Prepare the files that the repo owns. The pull does not write them:
   - In `skip` and `adopt` of `kit.toml`, change `.claude/skills/` to `.agents/skills/`. With the old
     path, the tool takes the unit and stops on its missing values.
   - Add each missing table of the [`kit.toml`](root/kit.toml) template to `kit.toml`, for example
     `[versioning]`, also when it is empty.
   - Add the two marker lines of each new block to its file, for example
     `# kit:skills-link-hook` and `# /kit` in `.pre-commit-config.yaml`.
   - In `AGENTS.md`, change `.claude/skills/` to `.agents/skills/` outside the kit blocks only. The pull
     changes the blocks, and an edit in a block gives a conflict.
   - When the repo has a CalVer bumpver config, change it to SemVer now ([Move from
     CalVer](#move-from-calver)).
5. Run `uv run python tools/kit_sync.py pull --major`. It writes the new units. The pull refuses a
   unit that has no hash in `kit.toml` and differs from the kit. Read the difference, then give
   `--replace <unit>` for each such unit in one command. Each kit skill
   that you moved in step 3 is such a unit, because the hash belongs to its old path.
6. Change each other link into `.claude/skills/` to `.agents/skills/`. `tools/check_links.py` names each
   one. Do not change a frozen copy.
7. Run `uv run pre-commit install`, then `uv run python tools/link_skills.py`. The second command
   makes `.claude/skills` for Claude Code. Run the first command once in each clone, and the second
   in each clone and each worktree.
8. In the workspace, move each worktree of the repo into `worktrees/`:
   `git worktree move <old folder> <workspace>/worktrees/<repo>-<subject>`. Then run
   `python tools/move_agent_history.py <old folder> <new folder>`, check what it prints, and run it
   again with `--write`. It points the chat history of Claude Code and Codex at the new folder.
9. Run `uv run python tools/kit_sync.py check` and the tests of the repo. They must pass.

[`tests/test_kit_sync.py`](tests/test_kit_sync.py) of this repository tests `pull` and `propose`.
It also checks that no unit holds the name of a repo, and that each placeholder of a unit has a
value in the [`kit.toml`](root/kit.toml) template.

### Imported skills

An imported skill is a skill that another repository writes. The kit gives one:
`writing-for-agents`, from [mattpocock/skills](https://github.com/mattpocock/skills) (MIT licence).
It is in `root/.agents/skills/writing-for-agents/`, as each other kit skill, and it is a file unit
of each of its files. Its `UPSTREAM.toml` gives the source, the release tag, the commit and the
SHA-256 of each file. `LICENSE` is the licence of the source.

- Do not edit an imported skill. `tools/upstream_skills.py check` fails on a hand edit. The kit
  workflow `repo-kit.yml` runs it on the kit. Send a fix to the source as a PR.
- The workflow `.github/workflows/upstream-skills.yml` of freemocap/project runs each Monday. It
  runs `tools/upstream_skills.py update` on each imported skill of the kit. The tool takes the newest
  release tag `v<MAJOR>.<MINOR>.<PATCH>` that is at least 14 days old. When the files of the skill
  changed, the workflow runs the kit checks and opens a PR with the new text, the new hashes and a
  change note. When they did not change, it does nothing.
- To take a release by hand, run
  `python repo-kit/root/tools/upstream_skills.py update writing-for-agents --root repo-kit/root`,
  with `--tag <tag>` for a given tag.
- A repo takes the new text with the next kit version, through `tools/kit_sync.py pull`.
- The STE rule does not apply to an imported skill. STE gives the words of the other texts, and
  `writing-for-agents` gives their structure.

#### Turn on the workflow

The workflow does not run until you do these steps. Do them in the repository that holds the
workflow (freemocap/project, or a fork of it).

1. Merge the workflow to the default branch. GitHub runs a scheduled workflow only from the default
   branch.
2. On a fork, open the **Actions** tab and enable the workflows. GitHub turns off Actions on a new
   fork.
3. Open **Settings > Actions > General**. Under **Workflow permissions**, select **Allow GitHub
   Actions to create and approve pull requests**, then select **Save**. Without this setting, the
   workflow cannot open its PR.
4. Open **Actions > Upstream skills** and select **Run workflow** to do a test. When the source has
   no new release, the log shows `writing-for-agents: same v1.3.2` and the workflow opens no PR.

GitHub stops a scheduled workflow after 60 days with no activity in the repository. To start it
again, open **Actions > Upstream skills** and select **Enable workflow**.

## Versions and releases

Each repo that ships code uses the same SemVer process ([ADR-8VYF](decisions/entries/8VYF-semver-versions-change-notes-and-pinned-releases.md)).
The repos that a freemocap installer contains take it first, through the kit. The other repos take
it when they choose.

### The rule

- **Form.** `MAJOR.MINOR.PATCH`, with the pre-release forms `-alpha.N`, `-beta.N` and `-rc.N` only.
  A new stage starts at `.0`. At `0.y.z`, a break steps the minor version.
- **Each file.** The release tag is `v<version>`, annotated. Python metadata holds the PEP 440 form
  (`2.0.0a26`). `__version__`, `package.json`, `Cargo.toml` and `tauri.conf.json` hold the SemVer
  form, with no `v`. Build metadata (`+<number>.g<sha>`) is added only by a build, never committed.
- **One version for each repo.** Each package of a repo has the repo version. A package gets its own
  version and its own tags (`<package>-v<version>`) only when it is published on its own schedule.
- **Change notes set the step.** A change that a user can see adds one file
  `changes/<name>.<major|minor|patch>.md`. The largest kind since the last release sets the next
  version. towncrier writes the notes into `CHANGELOG.md` at the release. Commit messages stay plain
  English and do not set the version.
- **Release.** `tools/release.py bump` runs towncrier and bumpver and commits `Release v<version>.`
  That commit goes into a release PR. After the merge, `tools/release.py publish` on the merged commit
  shows the commit and the tag, asks, makes the tag and pushes only the tag. A person with write
  access runs it, because a tag that a GitHub Action pushes with its default token starts no build.
  bumpver does not commit, tag or push ([ADR-1XYE](decisions/entries/1XYE-a-release-goes-through-a-pr-and-ships-only-in-the-installers.md)).
- **Only upstream releases.** A repository of the freemocap organization bumps the version and
  releases. `bump` and `publish` refuse a fork. A fork builds the full installers with no signature,
  as development builds ([ADR-RE85](decisions/entries/RE85-only-the-freemocap-repositories-release-and-a-fork-makes-development-builds.md)).
- **Installers only.** From 2.0, users get freemocap and the repos in it only through the installers.
  No repo publishes to PyPI.
- **A tag does not move.** A defect in a release gets a new version.
- **Spec versions.** A file format has a spec version in SemVer that skellyspecs owns. A release of
  a repo does not change it. When the format changes, skellyspecs steps the spec version by its own
  SemVer rules. Its `formats.toml` records the first app release that wrote each version
  ([ADR-3N10](decisions/entries/3N10-skellyspecs-steps-each-spec-version.md)).

### Adopt the process in a repo

1. Add `bumpver` and `towncrier` to the dev group, at releases at least 14 days old.
2. Add the bumpver config to `pyproject.toml` (or `bumpver.toml`). Use `{version}` for SemVer and
   `{pep440_version}` for Python metadata. For example:

   ```toml
   [tool.bumpver]
   current_version = "2.0.0-alpha.26"
   version_pattern = "MAJOR.MINOR.PATCH[-TAG.NUM]"
   commit = false
   tag = false
   push = false

   [tool.bumpver.file_patterns]
   "pyproject.toml" = ['current_version = "{version}"', 'version = "{pep440_version}"  # bumpver']
   "src/package/__init__.py" = ['__version__ = "{version}"']
   "ui/package.json" = ['"version": "{version}"']
   ```

3. Run `tools/kit_sync.py pull`. It brings `tools/release.py`, `towncrier.toml`, the workflow
   `versions.yml`, the hook `versions`, the block `versions` of `AGENTS.md` and the skills
   `add-change-note` and `release-version`.
4. Set `[versioning]` in `kit.toml`: at least `code_paths`, and `release_branches` when releases
   come from a branch other than `main`. When `code_paths` holds tests, add their patterns to
   `no_note_paths`, for example `"**/tests/**"`.
5. Add `CHANGELOG.md` with the line `<!-- towncrier release notes start -->`.
6. Make the label `no-change-note` in the GitHub repo.
7. Remove the old bump commands, for example `poe bump-alpha`, and the bumpver `commit`, `tag` and
   `push` settings.

### Move from CalVer

A repo changes its bumpver config from CalVer to SemVer in the same change that takes the kit.
`tools/release.py check` refuses a CalVer version, and the hook `versions` then stops each commit. The
change of the config releases nothing ([ADR-1XYE](decisions/entries/1XYE-a-release-goes-through-a-pr-and-ships-only-in-the-installers.md)).

1. Set the first SemVer version and the pattern as [Adopt the process in a
   repo](#adopt-the-process-in-a-repo) tells, and write the version into each file of
   `file_patterns`. Old CalVer tags can stay: `bump` ignores them.
2. Search the code for each use of the version: a comparison with an old CalVer version, and a read from
   the installed metadata, which holds the PEP 440 form (`2.0.0a0`, not `2.0.0-alpha.0`).
3. Delete each workflow that publishes to PyPI, before the first SemVer tag. GitHub runs the workflow
   files of the tagged commit, so a `v*` tag on a commit with such a workflow publishes the package.

Leave the v1 releases on PyPI. `pip install freemocap` 1.8.2 pins them.

### Pins in a product

A product that bundles repos, for example the freemocap installer, pins each repo to one release:

- `project.dependencies` gives the exact version (`skellycam==2.0.0a7`). It gives no range.
- The workspace sources give the tag of the same release (`tag = "v2.0.0-alpha.7"`), not a branch.
- The CI checkout clones the tag and fails when the package version is not the tag version. A
  release build fails when a source is a branch.
- The build records the name, version, tag and commit of each bundled repo. The About screen and
  the telemetry show them, and each release attaches them as `versions.json`.
- The workspace commands check out the pinned tags. A working branch starts from a tag.

### A set of repos in a product

Each repo of a product keeps its own version. A product release is the record of which version of
each repo goes with it ([ADR-XV3B](decisions/entries/XV3B-a-product-release-is-a-set-of-exact-repo-versions.md)).

- **The record.** The pins of the product are the one source. The release notes of the product list
  the version of each bundled repo, and a table in the docs of the product is made from the
  `versions.json` files.
- **Exact pins in each repo.** A library that depends on another repo of the product also pins it
  by an exact version and by its tag. It does not use a range or a commit. skellyspecs is not a repo
  of the product: it has no version of its own, so a repo pins a full commit SHA of it
  ([skellyspecs ADR-35EN](https://github.com/domisjustanumber/skellyspecs/blob/12b660880bb26657b9fd4a2f05b4fc7b3468111d/decisions/entries/35EN-skellyspecs-has-no-version-of-its-own.md)).
- **One version of a shared repo.** Repos that pin the same repo pin the same version. A check in
  the product fails on two different pins of one repo.
- **A release of a shared repo.** Each repo that pins it makes a patch release that only moves that
  pin. Then the product moves all of its pins in one PR.
- **Releases between product releases.** A repo releases when it needs to. The pin of the product
  moves only in a PR of the product, with a change note: `patch` for a fix, `minor` for a change
  that a user can see. An urgent fix gets a patch release of the product that only moves that pin.
- **Newer releases.** A check in the product lists the releases that are newer than its pins. A
  person moves the pins. No bot opens a PR.
- **Order.** A product release goes from the bottom of the dependency chain to the top. The product
  releases last. A final release of the product has no pre-release pin.
- **Major versions.** A break in a repo steps the major version of that repo only. The product
  steps its major version only when the product itself breaks.
- **A shared start.** The repos can start the new scheme at one shared version, together with the
  product. After that start, the versions move apart.

### Versions of the kit

The kit has its own SemVer version, in [`manifest.toml`](manifest.toml) and
[`bumpver.toml`](bumpver.toml). Its tags are `kit-v<version>`, and its change notes are in
[`changes/`](changes/) and [`CHANGELOG.md`](CHANGELOG.md).

- **Major:** a repo must act when it pulls, for example a unit moves, a new table of `kit.toml` is
  required or a unit is removed.
- **Minor:** a new unit, check or skill that a repo can take with no other change.
- **Patch:** a change of wording, or a fix.

Run the release commands from the root of this repository:
`python repo-kit/root/tools/release.py --root repo-kit --config release.toml next`.
A change of the kit text adds a change note in `changes/` of the kit. A repo gives a change back
only to this repository, through `propose`. A repo never takes kit text from another repo.

## Keep the kit current

This section applies until skellytracker takes `tools/kit_sync.py`. Then `pull` and `propose`
replace it.

This section is for the maintainers of skellytracker (skellytracker ADR-P3NK). The tool and config
files in `root/` are copies of the live files of skellytracker, with exact text edits that
remove the parts that belong only to skellytracker. The skellytracker tool
`tools/sync_bootstrap_kit.py` holds the list of copies and edits. It is the reference
implementation of the kit sync. `decisions/template.md` is also a copy.

The tool finds this folder in the checkout `../project`, next to the skellytracker checkout. When
skellytracker is in the `repos/` folder of this repository, the tool finds this folder two folders
up. When you change a live tool, a config or `decisions/template.md` in skellytracker:

1. In skellytracker, run `uv run python tools/sync_bootstrap_kit.py --write`.
2. Commit the changed kit files in a PR to this repository.
3. Link that PR from the skellytracker PR that changes the live file.

The kit templates also hold blocks of live text. A block is a whole section under a `## `
heading, or the text between the lines `<!-- kit:<name> -->` and `<!-- /kit -->` of the live file
and the template. The tool lists each block with its edits, and `--write` writes it too. To share
a new rule, put the same markers around it in the live file and in the template, add a `BLOCKS`
row, and run `--write`.

In skellytracker, `uv run pytest tools/tests` runs `--check` when this checkout is present. The CI
of skellytracker has no checkout of this repository, so it skips that test.

[`repo-kit/tests/test_repo_kit.py`](tests/test_repo_kit.py) runs the copied
decision-log check on the kit, so the kit log must stay valid. A second test copies `module/` into
the kit as two modules, fills in `{{ROOT}}` and `{{MODULE}}`, and runs the kit checks on the result.
The workflow `.github/workflows/repo-kit.yml` runs these tests on each push and PR. The
other kit files (`AGENTS.md`, `CLAUDE.md`, the other decision-log files, `gitignore-additions.txt`,
`doc-checks.yml` and the files in `module/`) are templates. Change the text outside the blocks by
hand when a rule of the skellytracker log changes.
