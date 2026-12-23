# Decision log of the kit

This log records the decisions about the agents and ADR kit itself: the sync, the tools and the
rules that the kit gives to each repo. Read this file before you
change the kit. The decisions of a repo that uses the kit stay in the log of that repo.

This log uses the rules of the kit: the [Rules](../root/decisions/README.md#rules) of the kit
index, and the skill [`change-decision-log`](../root/.agents/skills/change-decision-log/SKILL.md)
for each change of the log. Write each entry from the kit
[template.md](../root/decisions/template.md). The place of this log can change
([ADR-F3BD](entries/F3BD-the-kit-fits-the-workspace-layout-and-rules.md)).

## Index

### Active

These entries are `accepted`.

| # | Decision | Status |
|---|----------|--------|
| [B1QZ](entries/B1QZ-two-way-kit-sync.md) | The kit is a two-way hub: `kit_sync.py`, `manifest.toml` and a repo-owned `kit.toml` | accepted |
| [W045](entries/W045-lf-line-ends-in-each-repo.md) | LF line ends in each repo, set by `.gitattributes` and checked by `check_line_ends.py` | accepted |
| [8VYF](entries/8VYF-semver-versions-change-notes-and-pinned-releases.md) | SemVer in each repo: change notes, `tools/release.py`, and pinned releases in a product | accepted |
| [F3BD](entries/F3BD-the-kit-fits-the-workspace-layout-and-rules.md) | The kit fits the workspace: `repo-kit/`, skills in `.agents/skills/`, a kit cache, workspace rules win | accepted |
| [T8VP](entries/T8VP-writing-for-agents-is-an-imported-kit-skill.md) | `writing-for-agents` is an imported kit skill: the upstream text, hashes, a review step, a weekly PR | accepted |
| [XV3B](entries/XV3B-a-product-release-is-a-set-of-exact-repo-versions.md) | A product release is a set of exact repo versions: independent SemVer, exact pins in each repo, releases from the bottom up | accepted |
| [8NNK](entries/8NNK-the-ui-style-system-is-a-kit-unit.md) | The UI style system is a kit unit: `check_ui_style.py`, an agent hook, the skill `ui-style-system` and a rule in `AGENTS.md` | accepted |
| [87Q9](entries/87Q9-the-size-limit-rules-of-a-log-are-in-their-own-file.md) | The size-limit rules of a log are in `SIZE-LIMITS.md` of the skill `change-decision-log`, and the normative documents hold the lists of moved open work | accepted |
| [3N10](entries/3N10-skellyspecs-steps-each-spec-version.md) | skellyspecs steps each spec version in SemVer and records the first app release that wrote it; replaces the last sentence of 8VYF rule 10 | accepted |
| [1XYE](entries/1XYE-a-release-goes-through-a-pr-and-ships-only-in-the-installers.md) | A release goes through a PR, its tag comes after the merge, and 2.0 ships only in the installers; replaces 8VYF rule 7 and parts of 8VYF rule 4 and XV3B rule 6 | accepted |
| [1T7E](entries/1T7E-claude-skills-is-a-copy-when-windows-refuses-the-link.md) | `.claude/skills` is a generated copy when Windows refuses the link, and its hook has its own block; replaces the junction of F3BD rule 3 | accepted |
| [3WQ8](entries/3WQ8-fixes-from-the-first-pulls-of-kit-1-0-0-alpha-0.md) | Fixes from the first pulls of kit 1.0.0-alpha.0: the `open-work.md` limit, the merge of a lane, the certify tree rule, the skill table | accepted |
| [RE85](entries/RE85-only-the-freemocap-repositories-release-and-a-fork-makes-development-builds.md) | Only the freemocap repositories bump a version and release; a fork builds the installers unsigned, as development builds | accepted |
| [9A83](entries/9A83-a-change-of-tests-needs-no-change-note-and-a-change-note-is-not-code.md) | A change of tests needs no change note (`no_note_paths`), and a change note does not make a certify tree modified (tree rule version 4) | accepted |
| [908M](entries/908M-file-formats-change-in-skellyspecs-first.md) | A file format changes in skellyspecs first: the block `file-formats` of `AGENTS.md`; a new row in the expected results needs the agreement of the user | accepted |
| [E69V](entries/E69V-each-contributor-keeps-their-own-list-of-open-work.md) | Each contributor keeps their own list of open work, outside the repository; replaces the `open-work.md` rules of 87Q9 and 3WQ8 | accepted |

### Proposed

These entries wait for a decision of the user. Section is the section or area of the change, or
`none`.

| # | Decision | Section | Status |
|---|----------|---------|--------|

The entries that are `rejected`, `superseded by XXXX`, `absorbed into <path>#<anchor>`,
`evidence; used by XXXX`, `evidence; replaced by XXXX` or `done` are in [historical.md](historical.md).
The entries that are `evidence` are in [evidence.md](evidence.md).
