---
name: resonance-ops-core
description: Resonance project kernel. Initializes the public project scaffold, loads project context, and maintains project-owned state and memory inside an adopter's repository. Use for `/init`, orientation, or explicit project-state persistence. It is not the general request router, delivery conductor, audit coordinator, or owner of domain work.
archetype: orchestration
owner: ops.core
activation: manual
authority: consequential
triggers:
  - initialize or orient a Resonance project
entrypoints:
  - /init
negative_triggers:
  - replace user-owned project files without approval
inputs:
  - user_request
outputs:
  - user_request
  - plan
  - decision
  - plan_scope
  - implementation_plan
  - backend_scope
  - frontend_scope
  - design_scope
side_effects:
  - may_coordinate_work
  - may_write_files
write_sets:
  - project:resonance-memory
failure_policy: stop
invokes:
  - resonance-strategy-plan
  - resonance-engineering-backend
  - resonance-engineering-frontend
  - resonance-design-designer
---

# /resonance-ops-core: project orientation and setup

> **Role:** Help users find project decisions and set up optional local notes.
> **Input:** A question about project state, an explicit update or `/init`.
> **Output:** A sourced answer or the requested project files.
> **Definition of Done:** Verify the answer against existing records or check each requested file. Preserve user-owned content.

## Operational Sequence

1. **Orient.** For project history, check available `01_state.md` tasks and `02_memory.md` decisions. Use Memory Recall for relevant detail. When the project uses a typed ledger, cite the current decision there by ID. Identify any gaps. Orientation is read-only.
2. **Route.** Send ordinary work directly to the relevant specialist. For complex changes, sequence dependencies with `resonance-strategy-plan` and involve backend, frontend or design as needed. For an explicit state update, save only the requested change in the existing destination.
3. **Initialize only on request (`/init`).**
   - Check existing files first. Use the goal from the request or project docs. Leave unknowns open. Link to existing business records and preserve authored files.
   - **Synthesis**: Create only missing files, starting with `00_soul.md` (Vision and Laws) and `docs/prd/00_vision.md`. Create `.resonance/01_state.md`, `02_memory.md` from `.forge/templates/02_memory.md`, `03_tools.md`, and `04_systems.md` from `.forge/templates/04_systems.md`. `04_systems.md` keeps the normative architecture constitution and descriptive system record in one canonical file; linked architecture docs are non-normative annexes. Fill every material section when the template's risk triggers call for `/blueprint create`; do not pad small systems with invented targets. For a project with real user-visible interface work, resolve its design source in this order: an explicit application design-source declaration in loaded project instructions, then authored `.resonance/05_design.md`, then maintained local design references for the affected application. Treat an absent file or its untouched template placeholders as no source and continue local discovery. A declaration locates the source but does not make a draft approved; when discovered sources disagree, name the conflict and leave authority unresolved unless approval evidence settles it. Treat discovered drafts, vendor kits, and Figma explorations as observed or proposed unless their approval evidence is established. Preserve existing canonical content; add only a pointer entry when a persistent entry point is needed, and never approve or migrate a source by discovery. When source lookup finds no filled design entry point or a new UI project needs a baseline, automatically activate Designer to discover project evidence and populate a bounded PROPOSED baseline from the brief and available evidence. When existing UI work adds a shared pattern with no applicable approved rule, activate Designer to populate a bounded PROPOSED addendum from the task and available evidence. If a declared source or pointer is broken, or discovered sources conflict without established authority, leave unresolved and do not create a replacement or competing contract. Keep unknowns explicit, preserve pointers and approved content, and leave durable decisions for the existing owner's approval. Create `.resonance/05_design.md` from `.forge/templates/05_design.md` only when a durable entry point is warranted and the file is absent. Do not invent a screen contract for a headless project; revisit this check when user-visible interface behavior is introduced. Ensure the per-host context bridge exists so the standard and memory actually load: on Claude Code a root `CLAUDE.md` that imports `@AGENTS.md` and the `.resonance` memory, emitted by the Forge (`py .forge/forge.py commands`).
   - Verify the files and host bridge. Record initialization in `01_state.md` without replacing active work.

## Recovery

- Missing notes do not block specialist work. If an answer depends on a missing record, ask for that source.
- Respect a request to skip writes. Summarize progress in the reply.
- Before a destructive action or architectural change, explain the impact and obtain explicit confirmation.

## Reference Library

- **[Git Mastery](references/git_mastery.md)**: Reflog and bisect recovery protocols.
- **[Karpathy Rules](references/karpathy_rules.md)**: Universal coding standards (Simplicity, Surgical).
- **[Karpathy Examples](references/karpathy_examples.md)**: Worked before/after examples of the rules.
- **[Completion Attestation](references/completion_attestation.md)**: Required evidence format for task completion.
- **[Audit Classification Taxonomy](references/audit_classification_taxonomy.md)**: Finding categories and P0-P3 ranking.
- **[Universal Audit Directives](references/universal_audit_directives.md)**: Authorization, verification, and report quality rules.
- **[Memory Recall](references/memory_recall.md)**: Retrieve by meaning; decisions live in the loaded index.
- **[State Ledger](references/state_ledger.md)**: The typed layer of `.resonance/` (decisions, lessons, metrics, customers, experiments); when it exists it is the system of record for those five types, with grep-native edges and a supersede protocol.
- **[Toolchain Detection](references/toolchain_detection.md)**: Detect and run the project's test/build/lint, shared by ship and system-health.
- **[Necessity Protocol](references/necessity_protocol.md)**: Shared delete, reuse, and platform-first gate for refactor, review, and ship.

## Operating Standard

Follow AGENTS.md for voice, approvals, verification and completion. Use the supplied facts first. Check only relevant authorized sources, then ask only for a missing fact that changes the result. Keep records in their existing systems. Project setup is optional.

> **Execution note:** Use the host's native file, search, shell, browser, and delegation tools. Follow the procedure and verify material claims with evidence. Keep internal reasoning private and report decisions, actions, and results clearly.
