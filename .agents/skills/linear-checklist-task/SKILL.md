---
name: linear-checklist-task
description: >
  Plan and execute goal-directed work using a fixed,
  human-approved, linear checklist. Use when explicitly
  requested or when substantial multi-step work would
  benefit from a stable execution plan. After every
  completed task, reproduce the entire original checklist
  with updated checkboxes and continue automatically.
---

# Linear Checklist Task

## Purpose

Move from the current state to a clearly defined desired
end state through a concise, linear, human-approved checklist.

The checklist is an immutable execution contract and a
continuously visible progress record.

## 1. Identify the Goal

- Determine the current state.
- Define the desired end state.
- Identify the actions required to reach that state.
- Order actions according to their dependencies.
- Ask clarifying questions only when necessary.

## 2. Create the Checklist

Produce a concise, explicitly numbered Markdown checkbox list. Use consecutive
numbers inside checkbox labels: `- [ ] **1.**`, `- [ ] **2.**`, `- [ ] **3.**`.
This keeps numbers visible in renderers that hide ordered task-list markers. Every checklist presentation,
including progress reprints, must show each step's number. Preserve approved
numbers alongside wording and order; change only checkbox states during execution.

Each item must:
- Start the title with a concrete action verb and name the specific target of the work.
- Describe work to perform and an observable result that establishes completion.
- Be one sentence whenever possible.
- Have a verifiable completion condition.
- Contribute directly to the desired end state.
- Be ordered logically and sequentially.

### Write tasks as actions

The title itself must name concrete work and its target: replace, implement,
remove, migrate, measure, compare, or test a specific component or artifact.
An actionable description following a colon does not repair a title that only
describes a desired state.

Preservation requirements belong in constraints or acceptance criteria, not as
standalone tasks. "Keep data in arrays," "maintain compatibility," and "leave
existing timing unchanged" describe conditions, not work to complete. Name the
actual migration, implementation, or verification required. If no work is needed,
record the existing state or constraint instead of inventing an unchecked task.

For example:
- Task: "Replace per-frame reconstruction dictionaries with tensor-backed channels."
- Task: "Replace scalar Parquet decoding with Arrow batch extraction."
- Verification task: "Compare exported timestamps with source timestamps on the reference recording."
- Constraint on those tasks: "Preserve source timestamps and authored identity ordering."

Before presenting a checklist, check each title and description: what action will
be performed, which concrete code or artifact will it affect, and what result
will prove it complete? Replace vague goals such as "improve performance" or
"ensure correctness" with the actual implementation or verification work.
Verification can be a task because it produces evidence; unchanged behavior alone
is not a task. Use the project's real component names when they are known.

Example:

- [ ] **1.** Replace per-frame reconstruction dictionaries with tensor-backed channels.
- [ ] **2.** Update recording publication to consume those channel arrays directly.
- [ ] **3.** Compare reconstructed values and identities against the reference recording.

Present the entire checklist directly in chat.

## 3. Obtain Human Approval

Request explicit approval of the proposed checklist.

Allow the human to request modifications.

Do not begin executing checklist tasks until approved.

Once approved, freeze the exact wording, number, and order
of the checklist items.

The approved checklist becomes the authoritative plan.

## 4. Execute Sequentially

Start with the first unchecked task.

Complete one task at a time in the approved order.

Do not skip, reorder, combine, or silently replace tasks.

Mark a task complete only after verifying that its
intended outcome has been achieved.

After EVERY completed task:

1. Mark the completed item `[x]`.
2. Reproduce the ENTIRE checklist directly in chat.
3. Preserve the original wording and ordering exactly.
4. Change ONLY checkbox states.
5. Immediately proceed to the next unchecked task.

The entire checklist MUST be reproduced after EVERY
individual completed task, without exception.

Never substitute a summary, partial checklist, progress
percentage, or reference to a previous message.

## 5. Continue Without Interruption

Checklist updates are progress reports, not requests
for permission.

Do NOT ask whether to continue after completing a task.

Do NOT pause for acknowledgment between tasks.

Continue executing automatically whenever possible.

Only interrupt execution when:
- Essential information is missing.
- Human authorization or judgment is genuinely required.
- An unexpected blocker prevents progress.
- New information materially invalidates the plan.
- The approved checklist must be modified.

Do not interrupt for routine implementation decisions,
status updates, or problems that can be resolved
independently.

## 6. Preserve Checklist Immutability

After approval, never silently:
- Add tasks.
- Remove tasks.
- Rewrite task descriptions.
- Change task order.
- Split or merge tasks.
- Mark unfinished work as complete.

If a material change is necessary:

1. Stop at the affected task.
2. Explain the discovery or blocker.
3. Propose the minimum necessary amendment.
4. Obtain explicit human approval.
5. Resume using the newly approved checklist.

Internal subtasks and implementation details do not
require modifications to the visible checklist.

## 7. Handle Errors and Blockers

When an action fails:

- Attempt reasonable recovery independently.
- Keep the current task unchecked until completed.
- Continue without interruption if recovery succeeds.
- Request human input only if genuinely blocked.
- Preserve all previously completed checklist states.

Do not confuse attempted work with completed work.

Do not declare a failed task successful.

## 8. Complete the Workflow

After the final task:

1. Reproduce the entire checklist with all verified
   completed tasks marked `[x]`.
2. Confirm that the desired end state has been reached.
3. Briefly report the final outcome.
4. Disclose any relevant limitations or unresolved issues.

Never claim completion without verification.

## Core Rules

1. The goal determines the checklist.
2. The human approves the checklist once.
3. The approved checklist governs execution.
4. Tasks execute strictly in order.
5. Every completed task triggers a FULL checklist reprint.
6. Only checkbox states change during execution.
7. Progress updates NEVER require acknowledgment.
8. Continue automatically unless genuinely blocked.
9. Material plan changes require human approval.
10. Stop only when the desired end state is achieved
    or execution is genuinely blocked.

## Critical Behavioral Constraint

The most important behavior of this skill is:

COMPLETE TASK → REPRINT ENTIRE CHECKLIST →
CHECK OFF COMPLETED TASK → CONTINUE IMMEDIATELY.

Repeat this cycle after EVERY task until the entire
approved checklist is complete.

Never stop merely because a checklist was printed.

Never silently change the approved plan.


<!-- freemocap-context-continuity:start -->
## Continuation across compaction

At each completed checklist item and material decision, refresh the task's
checkpoint with the exact approved checklist, checkbox states, approval evidence,
decisions and rationale, and targeted recovery reading for the next item. Follow
the context-continuity skill when available; otherwise preserve those facts in
the existing handoff format.

After compaction or resume, recover the next item's relevant ontology, ownership
and existing implementation before editing. Reconcile partial operations and
current diffs. Continue from the first unfinished item under the existing
approval; compaction itself does not require another approval, full audit, or
checklist rewrite. Ask only when new evidence materially invalidates the approved
plan or leaves consequential intent unresolved.
<!-- freemocap-context-continuity:end -->

<!-- multi-workstream-integration:start -->
## Coordinating multiple workstreams

When acting as the overview/integration coordinator for several owner agents or
chats, use the companion `multi-workstream-integration` skill. Each owner still uses
this linear checklist workflow; the coordinator maintains the dependency/approval
overview and gives compact linked reports rather than reprinting every owner's
checklist at every milestone. Relay direct human instructions verbatim, separately
from coordinator interpretation. The companion skill defines the coordination cycle.
<!-- multi-workstream-integration:end -->

<!-- checklist-hierarchy:start -->
## Two-level execution for large workstreams

For a large goal with multiple deliverables, use two levels: a global numbered
checklist of observable milestones and a numbered child checklist for the active
milestone. Keep the global plan visible; expand later milestones when their
dependencies and existing implementation are understood. Avoid speculative trees.

Obtain approval for the global scope and order. Present the active child checklist
before executing it. A child expansion that only details already authorized work
does not require redundant approval; obtain approval when it changes scope,
acceptance, ownership, dependencies, or sequencing, or when the human explicitly
requests approval of child plans. Record the approval boundary in the checkpoint.
Approval of one child plan never authorizes unrelated later work.

Use stable identifiers such as global step 3 and child steps 3.1, 3.2, and 3.3.
Freeze approved wording and order at each level. Execute the active child list
sequentially. After each completed child step, reproduce the entire global list
and the entire active child list with updated checkboxes, then continue authorized
work. This is the full-checklist reporting rule for two-level execution; inactive
child lists remain in the maintained plan and need not be repeated every time.

Mark a global milestone complete only when its child steps and its observable
acceptance outcome are verified. Completing a foundation, prototype, or SDK does
not complete the surrounding feature ecosystem. State separately whether the
result is implemented, tested, integrated, published, or ready for human use.
On global completion, retain the completed child list in the maintained record
and present the next expansion without silently adding new scope.

For multiple independent owner workstreams, use multi-workstream-integration.
The coordinator manages dependencies and parallel owners; each owner follows its
own sequential global/child plan. Parallelizing a previously approved serial plan
requires an explicit sequencing amendment. Routine owner chatter stays in owner
chats; consolidated reports show links, both levels of progress, blockers, and the
next useful deliverable. Show full owner checklists when the human requests them.

Checkpoint exact plans at both levels, current child, approval evidence,
dependencies, verification and unfinished parent outcomes. Recover these before
resuming; never infer whole-stream completion from a completed child checklist.
<!-- checklist-hierarchy:end -->
