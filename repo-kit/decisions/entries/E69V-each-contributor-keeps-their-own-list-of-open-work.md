# E69V — Each contributor keeps their own list of open work, outside the repository

**Status:** accepted, 2026-12-23 (user, in the kit session).

## Decision

1. **The list.** A repository does not track open work. Each contributor keeps their own list. The block
   `decision-log` of `AGENTS.md` tells the agent to read the list of its user before a change, to add the
   work that it finds, and to add no to-do item to a tracked file. The kit names no tool for the list. A
   skill or a personal instruction of the contributor names it.
2. **`open-work.md`.** The file stays in each log as a short text with no items, because older entries link to
   it. It has no size limit, and it is not in the read path.
3. **The check.** `tools/check_decision_log.py` warns when an `open-work.md` holds a list item. An agent reads
   those items, and keeps them until the user moves them. The check becomes an error when each
   repository that uses the kit has moved its items.
4. **Facts stay.** A fact about the present code, a fact that is not verified and a weak point stay in the
   normative document that owns the code.
5. **Requests to the kit.** A request goes in the list of the user as work of the kit. This replaces the
   list `## Requests` of the open work of the kit.
6. **What this replaces.** The limit of `open-work.md` and the move of its items by kind
   ([ADR-87Q9](87Q9-the-size-limit-rules-of-a-log-are-in-their-own-file.md) rule 1), and rule 1 of
   [ADR-3WQ8](3WQ8-fixes-from-the-first-pulls-of-kit-1-0-0-alpha-0.md). The other rules of the two entries stay.

Plans, research notes and proposals do not change.

## Reason

- The items were the personal list of one contributor. They had no priority, and one job was often in the
  lists of two or more repositories.
- A repository holds work that is done. A list of work that is not done goes out of date in each branch and
  each worktree in a different way.
- The other contributors use other tools, so the kit gives the rule and not the tool.

## Consequences

- A repository that takes this kit text also moves its items ("Open work" in the kit
  [README](../../README.md#open-work)). Until then, the check warns.
- A contributor does not see the open work of another contributor.

## Alternatives rejected

- **An error at once.** An agent can delete the items to get a green run.
- **No `open-work.md`.** About 660 links in decided entries go to these files, and the body of a decided entry
  does not change.
- **The name of the tool in `kit.toml`.** It is a personal choice, and the repositories are public.
