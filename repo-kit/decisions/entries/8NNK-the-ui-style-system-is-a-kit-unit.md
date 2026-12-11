# 8NNK — The UI style system is a kit unit: a check, an agent hook, a skill and a rule

**Status:** accepted, 2026-12-11 (user, questions 25, 27 and 30 of the grilling of the UI style task of freemocap and skellycam).

## Decision

1. **The unit.** The kit gives the UI style unit: `tools/check_ui_style.py`,
   `tools/ui_style_hook.py`, `tools/tests/test_check_ui_style.py`, the skill
   `.agents/skills/ui-style-system/SKILL.md`, the block `ui-style` of `AGENTS.md` and the block
   `ui-style-hook` of `.pre-commit-config.yaml`. `manifest.toml` lists each part.
2. **The check.** `tools/check_ui_style.py` reads the table `[check_ui_style]` of `kit.toml`. It
   finds literal colours, ramp tokens and z-index numbers outside the token files, sizes and corners
   off the scale, raw elements and inline styles outside the component folder, and a changed copy of
   a shared style. A file fails when it has more findings than the ratchet baseline. A repository
   with no `ui_roots` passes.
3. **The hooks.** The pre-commit hook runs the check on the files of the commit. The agent hook
   `tools/ui_style_hook.py` runs it on a file after each edit of an agent. The kit gives the hook
   script. Each repository adds its own entry in `.claude/settings.json`, and the header of the hook
   gives that entry. Another agent runs the same command after each edit.
4. **The skill.** The skill is in `.agents/skills/` and `.claude/skills` links it
   ([ADR-F3BD](F3BD-the-kit-fits-the-workspace-layout-and-rules.md)). Its placeholders
   `{{UI_TOKEN_FILE}}`, `{{UI_COMPONENT_DIR}}`, `{{UI_STYLE_SOURCE}}`, `{{UI_DESIGN_NOTES}}` and
   `{{UI_BASELINE}}` come from `[values]` of `kit.toml`.
5. **A repository with no UI.** It puts the unit IDs in `skip` of `[sync]`.
6. **What stays in each repository.** The tokens, the components, the design choices and the
   baseline stay in the repository. So does the record of a style copy from another repository.

## Reason

- The user asked that the hooks, rules and skill of the UI style system go into the kit (question
  25), so that each repository with a UI keeps the same parts.
- The ratchet lets a repository start with its findings of today, and stops new ones.
- A hook for one agent alone does not serve the other agents. The pre-commit hook and the rule in
  `AGENTS.md` serve each agent, and the agent hook gives Claude Code the finding at the edit
  (question 30).

## Consequences

- freemocap and skellycam hold the same tools and skill today as local files. With the next `pull`,
  they become kit units ([open-work.md](../open-work.md)).
- A change of the check is a kit change, with a change note.

## Evidence

- On the branch `agent/ui-style-system` of the forks of freemocap and skellycam, on 2026-12-11, the
  check reported no finding over the baseline in each repository, and the 43 tests of
  `test_check_ui_style.py` passed (pytest, Python 3.13).

## Alternatives rejected

- **Stylelint and ESLint rules.** They need new packages in each UI, and they do not count a
  ratchet baseline per file. The user did not approve the packages.
- **A copy of the skill in `.claude/skills`.** Two copies can differ. The link serves each agent.

## Open work

[open-work.md](../open-work.md)
