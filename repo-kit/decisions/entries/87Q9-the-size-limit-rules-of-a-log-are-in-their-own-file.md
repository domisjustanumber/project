# 87Q9 — The size-limit rules of a decision log are in their own file of the skill change-decision-log

**Status:** accepted, 2026-12-11 (user, the review of the kit texts with the skill `writing-for-agents`).

## Decision

1. **A file of its own.** The rules for a log near its size limits are in
   `root/.agents/skills/change-decision-log/SIZE-LIMITS.md`, a kit file unit. They are the rules for
   long evidence, a PR that raises a limit, a read path or an index at 90% of its limit, the hard
   limit of `open-work.md`, and the move of items out of `open-work.md` by kind. The rules do not
   change.
2. **The pointers.** Step 6 of the skill tells the agent to read `SIZE-LIMITS.md` when
   `tools/check_decision_log.py` warns about a limit. A line of the block `log-change-rules` gives
   the same pointer, also before a PR raises a limit.
3. **The lists.** The lists for the items that move out of `open-work.md` (work not built, facts not
   verified and weak points) are in the normative documents of the repository, the value
   `NORMATIVE_DOCS`. Each normative document holds its own lists. This replaces the sentence
   "`AGENTS.md` names these lists".

## Reason

- No `AGENTS.md` of the kit or of the workspace names the three lists. An agent that followed the old
  sentence looked in `AGENTS.md` and found nothing.
- The size-limit rules apply only when a log is near a limit. In the skill, they were about a third
  of the Rules, and the agent read them at each change of a log. In their own file, the agent reads
  them only when the tool warns.

## Consequences

- A repo takes the new file with the next kit version, through `tools/kit_sync.py pull`. The first
  `pull` fills in `{{NORMATIVE_DOCS}}` from `kit.toml`.
