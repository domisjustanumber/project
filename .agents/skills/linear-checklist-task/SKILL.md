---
name: linear-checklist-task
description: >
  Linear checklist: plan and run multi-step work as a fixed, human-approved,
  numbered checklist, reprinted in full after each completed task. Use when
  asked for, or when substantial multi-step work needs a stable plan.
---

# Linear Checklist Task

Move from the current state to a clearly defined end state through a concise,
linear, human-approved checklist. Once approved, the checklist is a frozen
execution contract and the visible progress record.

The cycle this skill exists for, after every completed task:

**complete the task → reprint the entire checklist with its box ticked →
continue with the next task.**

## 1. Identify the goal

- Determine the current state and define the desired end state.
- Identify the actions that reach it, ordered by their dependencies.
- Ask clarifying questions only when the answer changes the plan.

## 2. Write the checklist

Write a numbered Markdown checkbox list with the number inside the label:
`- [ ] **1.**`, `- [ ] **2.**`, `- [ ] **3.**`. Renderers that hide ordered
task-list markers then still show each number, so every presentation of the
checklist, reprints included, shows it.

Each item:

- Starts its title with a concrete action verb and names the specific target.
- Describes work to perform and the observable result that proves it complete.
- Is one sentence whenever possible.
- Contributes directly to the end state, in dependency order.

The title itself names the work and its target: replace, implement, remove,
migrate, measure, compare or test a specific component or artifact. A title
that only describes a desired state stays vague even with an actionable
description after a colon.

Preservation requirements are constraints on tasks, not tasks: "keep data in
arrays", "maintain compatibility" and "leave existing timing unchanged" are
conditions. Name the actual migration, implementation or verification instead.
Verification is a task because it produces evidence. If no work is needed,
record the existing state or constraint.

Example, with the project's real component names:

- [ ] **1.** Replace per-frame reconstruction dictionaries with tensor-backed channels.
- [ ] **2.** Update recording publication to consume those channel arrays directly.
- [ ] **3.** Compare reconstructed values and identities against the reference recording.

Constraint on those tasks: "Preserve source timestamps and authored identity ordering."

Before you present the checklist, check each item: which action, on which code
or artifact, and which result proves it done? Replace vague goals such as
"improve performance" or "ensure correctness" with that work. Present the
entire checklist directly in chat.

## 3. Obtain approval

Ask the human to approve the checklist, and take their modifications. Start
the first task only after explicit approval. The approved wording, numbers and
order are then frozen; only checkbox states change during execution.

## 4. Execute in order

Start with the first unchecked task and complete one task at a time in the
approved order. Mark a task `[x]` only after you verify its intended outcome.
Attempted work stays unchecked.

After every completed task, reproduce the entire checklist directly in chat,
with the original wording, numbers and order, the new `[x]`, and nothing else
changed. A summary, a partial list, a percentage or a reference to an earlier
message is not a reprint. Then start the next unchecked task in the same turn.

A reprint is a progress report, not a request for permission. Continue
automatically. Pause only when:

- Essential information is missing.
- Human authorization or judgment is genuinely required.
- A blocker you cannot resolve prevents progress.
- New information materially invalidates the plan.

Routine implementation decisions and problems you can resolve yourself stay
inside the current task. When an action fails, attempt recovery, keep the task
unchecked until it is done, and keep every completed state.

## 5. Amend the plan

The approved checklist changes only through this amendment: no silent
addition, removal, rewording, reordering, split or merge. Internal subtasks
need no amendment.

1. Stop at the affected task.
2. Explain the discovery or blocker.
3. Propose the minimum necessary amendment.
4. Obtain explicit approval.
5. Resume with the newly approved checklist.

## 6. Finish

After the final task:

1. Reproduce the entire checklist with every verified task marked `[x]`.
2. Confirm, with evidence, that the end state is reached.
3. Report the outcome briefly.
4. Disclose relevant limitations and unresolved issues.

## Continuation across compaction

At each completed item and material decision, refresh the task's checkpoint as
the [context-continuity](../context-continuity/SKILL.md) skill describes. For
this skill it also holds the exact approved checklist, its checkbox states and
the approval evidence. After compaction or resume, continue from the first
unfinished item under the existing approval.

## Coordinating multiple workstreams

When you coordinate several owner agents or chats, use
[multi-workstream-integration](../multi-workstream-integration/SKILL.md). Each
owner still follows this skill; the coordinator keeps the overview and gives
compact linked reports instead of reprinting every owner's checklist.

## Two-level execution for large workstreams

For a large goal with several deliverables, use two levels: a global numbered
checklist of observable milestones, and a numbered child checklist for the
active milestone. Expand a later milestone only when its dependencies and
existing implementation are understood.

- Get approval for the global scope and order. Present each child checklist
  before you execute it. A child list that only details authorized work needs
  no new approval; get approval when it changes scope, acceptance, ownership,
  dependencies or sequencing, or when the human asks to approve child plans.
  Approval of one child plan authorizes only that plan.
- Number child steps under their milestone: 3.1, 3.2, 3.3. Freeze approved
  wording and order at each level, and execute the active child list in order.
- After each completed child step, reprint the entire global list and the
  entire active child list. Inactive child lists stay in the maintained plan.
- Mark a milestone complete only when its child steps and its observable
  acceptance outcome are verified. A finished foundation, prototype or SDK does
  not finish the feature around it. State separately whether the result is
  implemented, tested, integrated, published or ready for human use. Keep the
  completed child list in the maintained record, and present the next
  expansion within the approved scope.
- Parallelizing an approved serial plan needs an explicit sequencing amendment.
- Checkpoint both levels, the current child, approval evidence, dependencies,
  verification and unfinished parent outcomes.
