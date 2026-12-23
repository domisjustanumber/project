# FreeMoCap Polyrepo Workspace

This file governs work across this workspace and its independent repositories. Read any repository-specific `AGENTS.md` before editing inside that repository.

## Workspace layout and publishing

- Canonical checkouts live under `repos/` (including `repos/utils/`) and are defined by `repos.toml`.
- Disposable Git worktrees and throwaway clones must live under the ignored sibling `worktrees/` directory—**never** inside `repos/`.
- The outer repository ignores `/repos/` and `/worktrees/`. Publish only workspace tooling, instructions, manifest, skills, and tests to `https://github.com/freemocap/project`; never stage child repository contents.
- Child histories remain independent without Git submodules. Workspace commands (`poe setup`, `status`, `switch`, `branch`, `fetch`, `pull`, `align`) are documented in `README.md`.
- **Documentation progression:** Repositories start with a clean `README.md` + `AGENTS.md`; expand to a `@freemocap/skellydocs` `*-docs/` site only once usage and developer documentation outgrows them.

## Authorization and Git policy

- **Read-only inspection** (code, logs, datasets, diagnostics, `git --no-optional-locks`) is always allowed without asking.
- **Direct edits and testing** are authorized on an ongoing basis for task-related files, tests, and diagnostics. Verify output paths are ignored (`git check-ignore`) before creating generated artifacts; prefer `.test-artifacts/` (outer ignores do not apply inside child repos). Never hide source tests or fixtures with broad extension ignores.
- **Explicit owner confirmation required before:**
  - Creating or deleting any local or remote branch
  - Opening or closing any pull request (including drafts)
  - Performing any merge locally or remotely (including enabling auto-merge)
  - Destructive resets, discarding changes, untracking files, history rewrites, force-pushes, release tags, dependency/environment changes, or gCloud mutations
  - Name the repository, exact action, and branches/PR involved. Discussion or investigation authorizes inspection only.
- **Standing Git permission (subject to the gate above):** Task-related staging, commits, fetches, and pushes on the assigned branch within agreed repositories.
  - Commit messages must be **one sentence or less** and describe only the change.
  - **Never** include an agent name, AI attribution, or `Co-authored-by` trailer in commit messages, PR titles or descriptions, author/committer identity, branch names, or Git metadata. Use the existing human-configured Git identity.
  - Stay on the assigned branch; switch branches only on explicit instruction.
  - Before working in a repository not yet discussed for the task, pause that portion and ask the owner. Preserve unrelated edits.

## Architecture and repository ownership

Trace the actual code, tests, and contracts end-to-end before proposing changes. Treat missing context as a research obligation, not evidence that a design is missing.

### Thin Core and standalone sub-skellies

- **`skellycam`, `skellytracker`, and `skellyforge` must remain independently usable.** They must never import one another or Core (including in tests or type-only imports).
- **Keep Core (`freemocap`) thin.** Code belongs in Core only when it inherently coordinates multiple subrepositories (composition, adapters, cross-repo integration tests). Put single-component logic, schemas, recipes, and unit tests in the owning repo.
- Use editable local dependencies through normal package imports—never bypass boundaries with sibling-path imports or `PYTHONPATH` hacks.

| Path | Responsibility | Primary entry points |
| --- | --- | --- |
| `repos/freemocap/` | Core app: composes sub-skellies into realtime & posthoc pipelines + Electron UI | `freemocap/core/pipeline/{realtime,posthoc}/`, `core/{tasks,tracking,streaming}/`, `api/`, `freemocap-ui/` |
| `repos/skellycam/` | Standalone camera capture, sync, recording, and streaming (Python + Rust) | `skellycam/core/`, `skellycam/api/`, `skellycam-rust/`, `skellycam-ui/` |
| `repos/skellytracker/` | Standalone 2D detection, detector composition, and keypoint→landmark mappings | `skellytracker/core/`, `core/io/`, `core/tracker/`, `core/sessions/` |
| `repos/skellyforge/` | Standalone 3D geometry, generic skeleton definitions, reconstruction, biomechanics | `skellyforge/core/{math,skeleton,biomechanics}/`, `skellyforge/definitions/` |
| `repos/freemocap_blender_addon/` | Downstream Blender import, visualization, animation, and VRM export | `freemocap_blender_addon/freemocap_data_handler/`, `core_functions/`, `blender_ui/` |
| `repos/sdk/` | Reusable client, server, playback UI, and desktop packages (parallel extraction) | `packages/{client,server,ui,desktop}/` |
| `repos/freemocap.github.io/` | Federated documentation hub (`docs.freemocap.org`) | `data/repos.yml`, `docs/`, `concepts/` |
| `repos/utils/skellylogs/` | Shared logging configuration, handlers, and queue utilities | `skellylogs/`, `tests/` |
| `repos/utils/skellypings/` | Lightweight telemetry client (`skellypings/`) and separate server (`server/`) | `skellypings/`, `server/` |
| `repos/utils/skellydocs/` | Shared Docusaurus theme (`src/theme/`) and CLI (`src/bin/`) | `src/`, `templates/` |

### Tracking vocabulary and performance

- **Keypoint:** raw detector output (SkellyTracker).
- **Mapping:** rules converting keypoints into observations of named anatomical landmarks (owned and evaluated by SkellyTracker; distinct from Tracker's `Observation` container).
- **Landmark:** anatomical model point in a segment's local frame (SkellyForge).
- Keep numerical frame paths in dense arrays with prepared indices; do not introduce per-keypoint dictionaries or scalar loops on hot paths.

### File formats

`skellyspecs` owns the format of each file that another program reads. Before you change what a repository writes to such a file, follow [Change what the code writes](repos/skellyspecs/implementer-guide.md#change-what-the-code-writes): the spec change lands there first, then the code and its pin move together.

### Self-describing transport and stable client controls

**Transport is deliberately fully self-describing.** Every server message carries everything needed to interpret it independently without matching prior server/client state. Repeated wire metadata is an accepted tradeoff; do not propose delta-only metadata or state-dependent decoding during unrelated work. Before evaluating transport/visualization cost, trace encoding, connection-owned decoder caches/reconciliation, static-model subscriptions, and worker buffer reuse end-to-end.

**Client recovery and stable controls (owner invariant):** Server and client can fail or restart independently; a remembered client error must never block recovery or become a prerequisite for the next command.
- Keep action labels stable (e.g., "Real-time processing" stays "Real-time processing" before, during, and after failure; never substitute "Retry" or replay a saved failed request).
- Errors are diagnostics only—never disable a control, refuse a fresh request, or resurrect stale state because an earlier attempt failed.
- Derive active/inactive UI state strictly from current server observations; new full snapshots supersede old state, and late responses from obsolete connections are ignored.
- Test each recovery path through the visible control: a normal click with current settings after a failure, an independent server restart, a reconnect without a page refresh, and a late response from an old connection.
- See `repos/freemocap/current-work-plans/03-transport/message-protocol.md` ("Client recovery and stable controls").

## Code comments policy

- **Comment the why:** Non-obvious rationale, subtle failure modes/deadlocks, hardware/driver quirks, coordinate-frame or unit boundaries, and intentional architectural tradeoffs that a future reader or agent might otherwise "optimize" away. The code and Git history carry the what: mechanics, step play-by-play, banners, changelogs and old code stay out of comments.
- **Prefer code over prose:** If a constraint can be expressed via a type, enum, named helper, assertion, or test, make it code.
- **Update or delete on edit:** Whenever code changes, verify adjacent comments against the new behavior or delete them. Stale comments actively mislead both humans and agents.

## Branches, editable dependencies, and validation

- `repos/freemocap/pyproject.toml` is authoritative for dependency sources (`[tool.uv.sources]`) and branch targets (`[tool.freemocap.workspace.sources]`). Compare a dependency repo's active branch against Core's declaration and report mismatches before editing.
- Editable local checkouts allow cross-repository edits and validation without commit/push round-trips. Validate component behavior in the owning repo and integration in Core.
- Each Python repo owns its `pyproject.toml`, `uv.lock`, and `.venv`. Core defaults to `tracker-default` (CUDA on Windows/Linux, CPU on macOS); use `--no-default-groups --group cpu` for CPU-only Windows/Linux and never combine CPU and CUDA groups.
- Inspect `poe` task bodies before running them (`bump-*` commits, tags, and pushes; `poe update`/`poe go` pull and delete lockfiles). Do not delete lockfiles as routine setup.
- For external research or source-backed claims, follow the owning repository's `CITATIONS.md` and `references.bib`.

## Skills and continuity

- Workspace skills live exclusively in `.agents/skills/`. Claude Code reads them through `.claude/skills`, an untracked link (on Windows, a generated copy) that `poe setup` makes and updates; edit only `.agents/skills/`.
- Before you add or change a skill, an `AGENTS.md` or a `CLAUDE.md`, load [writing-for-agents](repo-kit/root/.agents/skills/writing-for-agents/SKILL.md) and review the change against it. It is imported unchanged from mattpocock/skills through the kit; never edit it (see [repo-kit/README.md](repo-kit/README.md#imported-skills)).
- For substantial multi-window work, follow [context-continuity](.agents/skills/context-continuity/SKILL.md) (checkpoints in ignored `.test-artifacts/continuity/<task-id>.md`) and use [agent-guidance/freemocap-recovery.md](agent-guidance/freemocap-recovery.md) to locate canonical domain contracts (`ontology.md`, `conventions.md`, `tensor-contract.md`, `RECORDING_CONTRACT.md`).
