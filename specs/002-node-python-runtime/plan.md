# Implementation Plan: Node/Python BUF Runtime Standard

**Branch**: `002-node-python-runtime` | **Date**: 2026-05-30 | **Spec**: `specs/002-node-python-runtime/spec.md`

**Input**: Feature specification from `/specs/002-node-python-runtime/spec.md`

## Summary

Define a concrete, narrow runtime standard for BUF: Node.js 24 LTS + TypeScript implements the user interaction shell; Python 3.13 + FastAPI/Pydantic/pytest implements the backend workflow and morphism kernel. The standard emphasizes traceability, typed envelopes, fault isolation, and test gates.

## Technical Context

Language/Version: Node.js 24 LTS with TypeScript; Python 3.13.

Primary Dependencies: TypeScript, FastAPI, Pydantic, pytest. Additional frontend/backend libraries require explicit plan justification.

Storage: Not prescribed by this standard. Effects are behind Python effect ports.

Testing: Node contract/interaction/e2e tests; Python contract/morphism/workflow/integration tests; traceability checks.

Target Platform: Web frontend or frontend adapter backed by Python HTTP API.

Project Type: Frontend + backend web-service architecture.

Performance Goals: Contract validation under 50 ms per request envelope; workflow trace overhead under 5 ms per step in local tests.

Constraints: No business truth in frontend; no implicit data repair outside morphisms; no untraced errors; no untyped cross-language payloads.

Scale/Scope: Initial runtime standard for one BUF repository with multiple BDD features and function world URLs.

## Constitution Check

GATE: Must pass before implementation.

### BDD Boundary Gate

- [x] Frontend events reference BDD scenarios but do not redefine requirements.

### World URL Identity Gate

- [x] API execution is keyed by canonical function world URL.

### Morphism Coverage Gate

- [x] Python morphisms own input-set matching, data diversity, mapping, and bug-derived branches.

### Workflow Composition Gate

- [x] Python workflows compose morphisms and own failure policy.

### Traceability Gate

- [x] Runtime envelope, errors, tests, and source files carry traceability references.

## Project Structure

### Documentation (this feature)

```text
specs/002-node-python-runtime/
├── spec.md
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── runtime-envelope.schema.yaml
└── tasks.md
```

### Source Code (future implementation)

```text
frontend/
├── src/app/
├── src/bdd/
├── src/contracts/
├── src/interactions/
├── src/api/
└── src/tests/

backend/
├── src/buf_backend/api/
├── src/buf_backend/contracts/
├── src/buf_backend/morphisms/
├── src/buf_backend/workflows/
├── src/buf_backend/effects/
└── tests/
```

## Phase 0: Research

Research output: `research.md`

Resolved decisions:

- Use Node 24 LTS for production frontend tooling.
- Use Python 3.13 for backend dependency compatibility and typed runtime.
- Use a single function execution route in v1.
- Use BUF envelope for all cross-language calls.
- Use explicit `BufError` for fault isolation.

## Phase 1: Design

Design outputs:

- `docs/node-python-runtime-standard.md`
- `data-model.md`
- `contracts/runtime-envelope.schema.yaml`
- `quickstart.md`

## Phase 2: Task Planning

Task output: `tasks.md`

Task strategy:

- Define contracts before code.
- Add traceability checks before implementation.
- Implement frontend API client and state machine before UI detail.
- Implement Python morphism tests before morphism code.
- Implement workflow tests before workflow execution engine.

## Complexity Tracking

Accepted complexity:

- FastAPI is allowed only at the API adapter boundary.
- Pydantic is allowed only for contract and boundary validation.
- TypeScript strict mode is mandatory.

Rejected complexity:

- Frontend framework-specific business abstractions.
- Multiple backend route styles for canonical functions in v1.
- Dynamic plugin-style morphism loading before the registry is proven.

## Re-Check After Design

- [x] The frontend standard is a small interaction-shell paradigm.
- [x] The backend standard is a small morphism-kernel paradigm.
- [x] Fault isolation is represented in errors and tests.
- [x] Traceability chain includes BDD, event, world URL, route, workflow, morphism, input set, tests, and source.
