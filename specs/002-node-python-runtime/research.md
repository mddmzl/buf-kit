# Research: Node/Python BUF Runtime Standard

## Decision 1: Node.js 24 LTS for frontend tooling

**Decision**: Use Node.js 24 LTS and TypeScript for the frontend interaction shell.

**Rationale**: Node 24 is Active LTS as of the current release schedule, making it the stable production choice. TypeScript strict mode gives the frontend enough type discipline without turning it into a backend domain layer.

**Alternatives Considered**:

- Node Current release: rejected because production standards should use LTS.
- Browser-only JavaScript without Node tooling: rejected because contract generation and tests need a reproducible toolchain.

## Decision 2: Python 3.13 for backend runtime

**Decision**: Use Python 3.13 for backend morphism and workflow execution.

**Rationale**: Python 3.13 is in bugfix support and offers a conservative dependency compatibility target. Python 3.14 can be adopted after dependency and CI proof.

**Alternatives Considered**:

- Python 3.14 immediately: deferred because it is newer and may expose dependency compatibility risk in real projects.
- Python 3.12: rejected because it is already in security-only support while 3.13 remains bugfix-supported.

## Decision 3: Frontend is an interaction shell

**Decision**: TypeScript owns state machines, events, API envelope handling, and rendering only.

**Rationale**: This keeps business truth in BDD and Python morphisms, making failures traceable.

**Alternatives Considered**:

- Full frontend domain model: rejected because it duplicates backend policy and breaks traceability.

## Decision 4: Backend is a morphism kernel

**Decision**: Python modules implement typed morphisms, workflow composition, effects, and BUF errors.

**Rationale**: Python is well suited for explicit data models and tests. The morphism kernel can remain independent of the web framework.

**Alternatives Considered**:

- Put business logic in FastAPI routes: rejected because routes are adapters, not morphisms.

## Decision 5: Single v1 execution route

**Decision**: Use `POST /api/world-functions/execute` for v1.

**Rationale**: The canonical identity is the `world_url`; one route simplifies contract testing and keeps REST route shape from becoming identity.

**Alternatives Considered**:

- One REST route per function: deferred until the world URL registry and projection rules are mature.

## Decision 6: Error envelope as fault-isolation mechanism

**Decision**: Every error includes `trace_id`, `scenario_id`, `world_url`, `layer`, `fault_owner`, `workflow_ref`, `morphism_ref`, and `input_set`.

**Rationale**: These fields allow teams to isolate failures to the correct artifact and test layer.

**Alternatives Considered**:

- Framework-native HTTP errors: rejected because they lose BUF traceability context.
