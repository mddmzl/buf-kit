# BUF Constitution

## Core Principles

### I. BDD Owns User-Visible Risk

Every feature MUST start with BDD scenarios that describe observable user interaction, business acceptance, permissions, and user-visible failure behavior. BDD MUST NOT contain internal storage, class, queue, algorithm, or deployment details. Ambiguous user requirements MUST be marked as `NEEDS CLARIFICATION` in the spec before planning begins.

### II. World URL Owns Identity

Every stable physical reality, logical resource, function, policy, and event referenced by a BUF feature MUST have one canonical world URL. The world URL identifies what the thing is; runtime routes, database IDs, filenames, and function names are implementation projections and MAY change without changing identity.

### III. Morphisms Own Functional Mapping

Every backend function MUST be represented as a morphism with explicit source, target, input sets, output sets, mapping strategies, errors, side effects, idempotency, observability, and compensation where needed. Data diversity, exceptional branches, compatibility handling, and known bug boundaries MUST be contained inside morphism definitions.

### IV. Workflows Own Backend Composition

Backend capability MUST be organized as workflows that compose morphisms through sequence, branch, parallelism, and compensation. A workflow MUST be traceable to BDD scenarios and world URLs, but it MUST NOT become a second requirements document.

### V. Traceability Is a Release Gate

No implementation is complete unless BDD scenarios, world URLs, workflows, morphisms, contracts, tests, and source files can be traced in both directions. A change in any layer MUST report impacted artifacts in the other layers before release.

### VI. Node/Python Runtime Boundary

BUF runtime implementations MUST use Node.js 24 LTS with TypeScript as the frontend interaction shell and Python 3.13 as the backend morphism/workflow kernel unless a later approved spec amends this rule. Frontend code MUST NOT own business truth, morphism input-set matching, data repair, or backend policy. Python backend code MUST isolate business mapping inside morphisms, composition inside workflows, and external side effects inside effect ports.

## BUF Quality Gates

### BDD Boundary Gate

- Each user story has at least one Given/When/Then acceptance scenario.
- User-visible risks are captured in BDD.
- Implementation details are absent from BDD.
- Open business questions are explicitly marked.

### World URL Identity Gate

- Stable nouns and functions have canonical world URLs.
- Each world URL declares owner, domain, kind, lifecycle, and version policy.
- Runtime URL changes do not change world identity.
- Duplicate identity is rejected before implementation.

### Morphism Coverage Gate

- Each function world URL has at least one morphism.
- Each morphism declares normal, invalid, and at least one boundary input set.
- Each input set maps to a named strategy or rejection path.
- Side-effecting morphisms declare idempotency and compensation.

### Workflow Composition Gate

- Backend functions are composed through workflows, not unmanaged endpoint chains.
- Workflow edges declare sequence, branch, parallel, or compensation semantics.
- Every workflow node references a morphism.
- Every workflow entry references a world URL and BDD scenario.

### Runtime Fault-Isolation Gate

- Every frontend backend call carries `trace_id`, `scenario_id`, and `world_url`.
- Every backend error includes `layer`, `fault_owner`, `workflow_ref`, `morphism_ref`, and `input_set` where applicable.
- Every morphism has normal, invalid, and boundary input-set tests.
- Every P1 scenario has frontend interaction, backend morphism, workflow, and contract tests.

## Governance

This constitution governs all BUF specs and plans. Plans MUST run the quality gates before research and again after design. Any gate failure MUST be documented with a reason and a remediation task in `tasks.md`.

**Version**: 1.0.0 | **Ratified**: 2026-05-30 | **Last Amended**: 2026-05-30
