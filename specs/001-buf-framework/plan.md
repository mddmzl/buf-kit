# Implementation Plan: BUF BDD/World URL/Morphism Framework

**Branch**: `001-buf-framework` | **Date**: 2026-05-30 | **Spec**: `specs/001-buf-framework/spec.md`

**Input**: Feature specification from `/specs/001-buf-framework/spec.md`

## Summary

Build BUF as a spec-first framework that turns vibe coding requests into BDD scenarios, canonical world URLs, morphism definitions, workflow compositions, and traceability reports. The initial delivery is documentation and machine-readable contracts; runtime implementation can follow these artifacts.

## Technical Context

Language/Version: Markdown and YAML for v1 artifacts; runtime language TBD.

Primary Dependencies: spec-kit style repository layout; optional future parser for Gherkin/YAML.

Storage: File-based artifacts for v1; registry database TBD for runtime.

Testing: Contract linting, schema validation, traceability checks, and BDD review.

Target Platform: AI coding agent workflow and local repository.

Project Type: Specification framework / library-ready architecture.

Performance Goals: Traceability checks complete in under 5 seconds for 100 scenarios in file-based MVP.

Constraints: Avoid hiding implementation complexity in BDD; avoid `any -> any` morphisms; every function must be traceable.

Scale/Scope: Initial framework supports one repository, multiple features, and text-based artifacts.

## Constitution Check

GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.

### BDD Boundary Gate

- [x] User-visible risks are represented in BDD scenarios.
- [x] Implementation details are excluded from BDD.
- [x] Clarification markers are supported.

### World URL Identity Gate

- [x] Canonical world URL format is defined.
- [x] Runtime projection is separated from canonical identity.
- [x] Duplicate identity detection is required.

### Morphism Coverage Gate

- [x] Morphism model includes input sets, output sets, mapping strategies, errors, side effects, idempotency, and compensation.
- [x] Data diversity and bug boundaries are explicitly assigned to morphisms.

### Workflow Composition Gate

- [x] Backend capability is organized as workflows of morphisms.
- [x] Workflow edges declare sequence, branch, parallel, or compensation semantics.

## Project Structure

### Documentation (this feature)

```text
specs/001-buf-framework/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── buf-core.schema.yaml
└── tasks.md
```

### Source Code (repository root)

```text
docs/
└── buf-architecture.md

.specify/
└── memory/
    └── constitution.md

skills/
└── buf-spec-kit/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    └── references/
        └── buf-model.md
```

Future runtime structure:

```text
src/
├── bdd/
├── world-url/
├── morphism/
├── workflow/
└── traceability/

tests/
├── contract/
├── integration/
└── unit/
```

## Phase 0: Research

Research output: `research.md`

Questions:

- How should BUF adapt spec-kit artifacts without requiring the CLI at v1?
- What is the minimal world URL identity schema?
- What fields must a morphism declare to isolate data diversity and bug risks?
- What traceability links are required for release gating?

## Phase 1: Design

Design outputs:

- `data-model.md`: Defines BddScenario, WorldUrl, Morphism, InputSet, Workflow, TraceabilityLink.
- `contracts/buf-core.schema.yaml`: Machine-readable schema for world URLs, morphisms, workflows, and traceability.
- `quickstart.md`: Manual validation scenarios for humans and agents.
- `docs/buf-architecture.md`: Optimized architecture narrative.
- `skills/buf-spec-kit/`: Codex skill for future BUF spec generation.

## Phase 2: Task Planning

Task output: `tasks.md`

Task strategy:

- Start with shared documentation and constitution.
- Define contracts before runtime implementation.
- Treat each user story as independently testable.
- Add validation tasks before any future code generation.

## Complexity Tracking

No additional runtime services are introduced in v1. Graph database, workflow engine, URL registry service, and parser implementation are deferred until a later runtime feature spec.

## Re-Check After Design

- [x] BDD terms are clear and bounded.
- [x] World URL identity is separated from HTTP routing.
- [x] Morphism model explicitly handles multiple input sets.
- [x] Workflows compose morphisms rather than replacing BDD.
- [x] Traceability is present in constitution, spec, plan, contracts, and tasks.
