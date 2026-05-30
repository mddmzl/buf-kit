---
description: "Task list for Node/Python BUF runtime standard"
---

# Tasks: Node/Python BUF Runtime Standard

**Input**: Design documents from `/specs/002-node-python-runtime/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/  
**Tests**: Required because this standard is about traceability, fault isolation, and test gates.

## Phase 1: Setup

- [x] T001 Create `docs/node-python-runtime-standard.md`
- [x] T002 Create `specs/002-node-python-runtime/spec.md`
- [x] T003 Create `specs/002-node-python-runtime/plan.md`
- [x] T004 Create `specs/002-node-python-runtime/contracts/`

## Phase 2: Foundational Runtime Decisions

- [x] T005 [P] Document Node.js 24 LTS frontend choice in `docs/node-python-runtime-standard.md`
- [x] T006 [P] Document Python 3.13 backend choice in `docs/node-python-runtime-standard.md`
- [x] T007 Define frontend interaction-shell paradigm in `docs/node-python-runtime-standard.md`
- [x] T008 Define backend morphism-kernel paradigm in `docs/node-python-runtime-standard.md`

## Phase 3: User Story 1 - Frontend Interaction Shell (P1)

- [x] T009 [US1] Define TypeScript strict compiler posture in `docs/node-python-runtime-standard.md`
- [x] T010 [US1] Define frontend state-machine pattern in `docs/node-python-runtime-standard.md`
- [x] T011 [US1] Define frontend API client rules in `docs/node-python-runtime-standard.md`
- [x] T012 [US1] Add frontend entities to `specs/002-node-python-runtime/data-model.md`

## Phase 4: User Story 2 - Python Morphism Kernel (P1)

- [x] T013 [US2] Define Python result and error type in `docs/node-python-runtime-standard.md`
- [x] T014 [US2] Define morphism module shape in `docs/node-python-runtime-standard.md`
- [x] T015 [US2] Define workflow module shape in `docs/node-python-runtime-standard.md`
- [x] T016 [US2] Add PythonMorphism and PythonWorkflow entities to `specs/002-node-python-runtime/data-model.md`

## Phase 5: User Story 3 - Cross-Language Contract (P1)

- [x] T017 [US3] Define request and response envelopes in `docs/node-python-runtime-standard.md`
- [x] T018 [US3] Create `specs/002-node-python-runtime/contracts/runtime-envelope.schema.yaml`
- [x] T019 [US3] Define single v1 API route in `docs/node-python-runtime-standard.md`
- [x] T020 [US3] Create runtime fixture in `specs/002-node-python-runtime/examples/approval-submit.runtime.yaml`

## Phase 6: User Story 4 - Fault Isolation (P1)

- [x] T021 [US4] Define fault ownership table in `docs/node-python-runtime-standard.md`
- [x] T022 [US4] Define required error fields in `docs/node-python-runtime-standard.md`
- [x] T023 [US4] Add BufError schema in `specs/002-node-python-runtime/contracts/runtime-envelope.schema.yaml`

## Phase 7: User Story 5 - Tests and Traceability (P2)

- [x] T024 [US5] Define test pyramid in `docs/node-python-runtime-standard.md`
- [x] T025 [US5] Define morphism test matrix in `docs/node-python-runtime-standard.md`
- [x] T026 [US5] Define traceability record in `docs/node-python-runtime-standard.md`
- [x] T027 [US5] Add RuntimeTraceabilityLink schema in `specs/002-node-python-runtime/contracts/runtime-envelope.schema.yaml`

## Phase 8: Validation

- [x] T028 Validate YAML parseability for runtime contract
- [x] T029 Check generated artifacts for unfinished markers and incomplete tasks
- [x] T030 Update task statuses after validation

## Dependencies & Execution Order

- T001-T004 must happen first.
- T005-T008 define the runtime boundaries.
- US1 and US2 can proceed in parallel after foundational tasks.
- US3 depends on US1 and US2 boundary definitions.
- US4 depends on the contract envelope.
- US5 depends on all previous stories.

## Future Implementation Order

1. Add contract examples.
2. Add TypeScript contract types and API client tests.
3. Add Python Pydantic models and contract tests.
4. Add first morphism with input-set tests.
5. Add first workflow with compensation test.
6. Add traceability checker.
