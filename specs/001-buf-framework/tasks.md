---
description: "Task list for BUF BDD/World URL/Morphism framework"
---

# Tasks: BUF BDD/World URL/Morphism Framework

**Input**: Design documents from `/specs/001-buf-framework/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/  
**Tests**: Contract and traceability validation tasks are included because BUF is a specification framework.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel because it touches different files.
- **[Story]**: Which user story the task supports.
- Include exact file paths in descriptions.

## Phase 1: Setup

**Purpose**: Establish the spec-kit style artifact structure.

- [x] T001 Create `.specify/memory/constitution.md`
- [x] T002 Create `specs/001-buf-framework/spec.md`
- [x] T003 [P] Create `docs/buf-architecture.md`
- [x] T004 [P] Create `specs/001-buf-framework/contracts/`

---

## Phase 2: Foundational

**Purpose**: Define shared BUF concepts that block all user stories.

- [x] T005 Define BDD, world URL, morphism, input set, workflow, and traceability terminology in `docs/buf-architecture.md`
- [x] T006 Define BUF constitutional gates in `.specify/memory/constitution.md`
- [x] T007 Define core entities in `specs/001-buf-framework/data-model.md`
- [x] T008 Define machine-readable artifact schema in `specs/001-buf-framework/contracts/buf-core.schema.yaml`

**Checkpoint**: Foundation ready. User story validation can proceed.

---

## Phase 3: User Story 1 - BDD Requirement Risk Boundary (Priority: P1)

**Goal**: Natural-language requirements are captured as user-visible BDD scenarios.

**Independent Test**: Inspect `spec.md` and confirm BDD scenarios capture user risk without implementation details.

- [x] T009 [US1] Add acceptance scenarios for natural language to BDD conversion in `specs/001-buf-framework/spec.md`
- [x] T010 [US1] Add BDD Boundary Gate to `.specify/memory/constitution.md`
- [x] T011 [US1] Document BDD responsibility boundary in `docs/buf-architecture.md`

**Checkpoint**: User Story 1 is independently reviewable.

---

## Phase 4: User Story 2 - World URL Identity (Priority: P1)

**Goal**: Stable physical realities and functions have canonical identity.

**Independent Test**: Verify world URL examples and schema pattern.

- [x] T012 [US2] Define world URL format in `docs/buf-architecture.md`
- [x] T013 [US2] Add `WorldUrl` entity in `specs/001-buf-framework/data-model.md`
- [x] T014 [US2] Add `WorldUrl` schema in `specs/001-buf-framework/contracts/buf-core.schema.yaml`
- [x] T015 [US2] Add World URL Identity Gate in `.specify/memory/constitution.md`

**Checkpoint**: User Story 2 is independently reviewable.

---

## Phase 5: User Story 3 - Morphism Mapping and Data Diversity (Priority: P1)

**Goal**: Backend mappings contain multiple input sets and explicit handling strategies.

**Independent Test**: Verify morphism schema requires at least three input sets and includes mapper/error/effect fields.

- [x] T016 [US3] Define morphism responsibility boundary in `docs/buf-architecture.md`
- [x] T017 [US3] Add `Morphism` and `InputSet` entities in `specs/001-buf-framework/data-model.md`
- [x] T018 [US3] Add `Morphism` and `InputSet` schemas in `specs/001-buf-framework/contracts/buf-core.schema.yaml`
- [x] T019 [US3] Add Morphism Coverage Gate in `.specify/memory/constitution.md`

**Checkpoint**: User Story 3 is independently reviewable.

---

## Phase 6: User Story 4 - Workflow Composition (Priority: P2)

**Goal**: Backend function organization is expressed as workflows of morphisms.

**Independent Test**: Verify workflow schema requires nodes, edges, entry world URL, and edge semantics.

- [x] T020 [US4] Document workflow composition model in `docs/buf-architecture.md`
- [x] T021 [US4] Add `Workflow` entity in `specs/001-buf-framework/data-model.md`
- [x] T022 [US4] Add workflow schemas in `specs/001-buf-framework/contracts/buf-core.schema.yaml`
- [x] T023 [US4] Add Workflow Composition Gate in `.specify/memory/constitution.md`

**Checkpoint**: User Story 4 is independently reviewable.

---

## Phase 7: User Story 5 - Spec-Kit Artifacts and Skill (Priority: P2)

**Goal**: Provide artifacts and a Codex skill for future BUF spec generation.

**Independent Test**: Run skill validation and inspect generated artifact tree.

- [x] T024 [US5] Create `specs/001-buf-framework/plan.md`
- [x] T025 [US5] Create `specs/001-buf-framework/research.md`
- [x] T026 [US5] Create `specs/001-buf-framework/quickstart.md`
- [x] T027 [US5] Create `skills/buf-spec-kit/SKILL.md`
- [x] T028 [US5] Create `skills/buf-spec-kit/references/buf-model.md`
- [x] T029 [US5] Validate skill with skill-creator quick validation

---

## Phase 8: Polish & Cross-Cutting Concerns

- [x] T030 [P] Check Markdown headings and file paths across generated artifacts
- [x] T031 [P] Check YAML parseability for `contracts/buf-core.schema.yaml`
- [x] T032 Update task statuses after validation

## Dependencies & Execution Order

- Setup tasks T001-T004 must precede all others.
- Foundational tasks T005-T008 block user story tasks.
- US1, US2, and US3 are all P1 and can be reviewed independently after foundational tasks.
- US4 depends on morphism terminology from US3.
- US5 depends on all previous artifacts.

## Implementation Strategy

### MVP First

1. Complete constitution, architecture, spec, data model, and contract.
2. Validate BDD, world URL, morphism, and workflow boundaries manually.
3. Add skill for repeatable future generation.
4. Run validation and update task statuses.

### Future Runtime

1. Add schema validator.
2. Add world URL registry.
3. Add morphism/workflow parser.
4. Add traceability report generator.
