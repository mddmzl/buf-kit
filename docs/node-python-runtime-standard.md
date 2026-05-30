# BUF Node/Python Runtime Standard

## 1. Runtime Choice

BUF runtime uses one narrow language split:

- **Frontend**: Node.js 24 LTS with TypeScript, ESM modules, strict typing, and a finite-state interaction adapter.
- **Backend**: Python 3.13 with FastAPI, Pydantic models, pytest, and a morphism/workflow kernel.
- **Upgrade lane**: Python 3.14 is allowed only after dependency and CI compatibility are proven. Node Current releases are not allowed for production branches.

The split is intentional. Node/TypeScript owns the user interaction shell. Python owns workflows, morphisms, data normalization, side effects, and fault isolation.

## 2. Small Paradigm

### 2.1 Frontend Paradigm: Interaction Shell

The frontend is a thin shell around BDD-driven user interaction.

Allowed responsibilities:

- Render user-visible state.
- Capture user actions.
- Convert user actions into `BufEvent`.
- Call backend world-function endpoints.
- Display backend results and user-visible errors.
- Attach trace ids and scenario ids to every call.

Forbidden responsibilities:

- No business policy decisions.
- No direct persistence.
- No morphism input-set matching.
- No hidden retry loops beyond the approved request policy.
- No data repair for dirty backend data.

Frontend rule: if logic affects business truth, it belongs in Python morphisms. If logic affects only display, accessibility, or interaction ergonomics, it can stay in TypeScript.

### 2.2 Backend Paradigm: Morphism Kernel

The backend is a workflow executor over morphisms.

Allowed responsibilities:

- Validate runtime contracts.
- Match input sets.
- Execute morphism mappers.
- Compose morphisms into workflows.
- Isolate side effects.
- Emit audit, trace, logs, and metrics.
- Return typed `BufResult` or `BufError`.

Forbidden responsibilities:

- No user-facing requirement invention.
- No UI state branching.
- No untracked side effects.
- No broad `except Exception` returning generic failure without morphism and trace context.
- No implicit data cleanup outside declared input sets.

Backend rule: every branch that exists because of data diversity, compatibility, edge case, or bug history must appear in a morphism input set or workflow failure policy.

## 3. Repository Layout

```text
frontend/
├── package.json
├── tsconfig.json
├── src/
│   ├── app/
│   │   ├── routes.ts
│   │   └── shell.ts
│   ├── bdd/
│   │   └── scenario-map.ts
│   ├── contracts/
│   │   ├── buf-event.ts
│   │   ├── buf-result.ts
│   │   └── generated/
│   ├── interactions/
│   │   ├── state-machine.ts
│   │   └── dispatch.ts
│   ├── components/
│   ├── api/
│   │   └── buf-client.ts
│   ├── telemetry/
│   │   └── trace.ts
│   └── tests/
│       ├── contract/
│       ├── interaction/
│       └── e2e/

backend/
├── pyproject.toml
├── src/
│   └── buf_backend/
│       ├── api/
│       │   ├── app.py
│       │   ├── routes.py
│       │   └── errors.py
│       ├── contracts/
│       │   ├── event.py
│       │   ├── result.py
│       │   └── world_url.py
│       ├── morphisms/
│       │   ├── registry.py
│       │   └── approval/
│       │       ├── submit_approval.py
│       │       └── tests.py
│       ├── workflows/
│       │   ├── engine.py
│       │   └── approval_submit.py
│       ├── effects/
│       │   ├── audit.py
│       │   ├── persistence.py
│       │   └── outbox.py
│       ├── traceability/
│       │   └── links.py
│       └── observability/
│           ├── logging.py
│           └── tracing.py
└── tests/
    ├── contract/
    ├── integration/
    ├── morphism/
    └── workflow/
```

## 4. Cross-Language Contract

Node and Python communicate only through the BUF envelope.

### 4.1 Request Envelope

```json
{
  "trace_id": "trc_01H...",
  "scenario_id": "BDD-APPROVAL-001",
  "world_url": "buf://world/workflow/function/submit-approval",
  "event": {
    "type": "approval.submit.clicked",
    "actor": "buf://world/identity/physical/user/U-2001",
    "payload": {}
  },
  "client_context": {
    "route": "/approvals/A-1001",
    "locale": "zh-CN"
  }
}
```

Required fields:

- `trace_id`: Created in frontend when absent, propagated everywhere.
- `scenario_id`: BDD scenario that motivated the user action.
- `world_url`: Canonical function identity.
- `event.type`: User interaction event name.
- `event.actor`: Canonical actor identity where available.
- `event.payload`: User input only; no backend-derived truth.

### 4.2 Response Envelope

```json
{
  "trace_id": "trc_01H...",
  "scenario_id": "BDD-APPROVAL-001",
  "world_url": "buf://world/workflow/function/submit-approval",
  "ok": true,
  "data": {},
  "error": null,
  "links": {
    "workflow": "approval-submit",
    "morphism": "submit-approval"
  }
}
```

Error responses use the same envelope:

```json
{
  "trace_id": "trc_01H...",
  "scenario_id": "BDD-APPROVAL-001",
  "world_url": "buf://world/workflow/function/submit-approval",
  "ok": false,
  "data": null,
  "error": {
    "code": "MORPHISM_INPUT_INVALID",
    "message": "用户无权提交该审批",
    "layer": "morphism",
    "fault_owner": "backend",
    "bdd_ref": "BDD-APPROVAL-001",
    "workflow_ref": "approval-submit",
    "morphism_ref": "submit-approval",
    "input_set": "invalid_actor",
    "retryable": false,
    "details": {}
  },
  "links": {
    "workflow": "approval-submit",
    "morphism": "submit-approval"
  }
}
```

## 5. Frontend TypeScript Standard

### 5.1 TypeScript Mode

Required compiler posture:

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "exactOptionalPropertyTypes": true,
    "noImplicitOverride": true,
    "noFallthroughCasesInSwitch": true
  }
}
```

### 5.2 Naming

- BDD scenario ids: `BDD-<DOMAIN>-<NNN>`.
- Frontend events: `<domain>.<action>.<past-or-trigger>`, e.g. `approval.submit.clicked`.
- TypeScript files: kebab-case.
- Types and interfaces: PascalCase.
- Functions: camelCase.
- Constants: SCREAMING_SNAKE_CASE only for build-time constants.

### 5.3 State Machine

Every user flow uses explicit states:

```ts
type InteractionState =
  | { tag: "idle" }
  | { tag: "editing"; draft: ApprovalDraft }
  | { tag: "submitting"; traceId: string }
  | { tag: "succeeded"; result: ApprovalResult }
  | { tag: "failed"; error: BufError };
```

Rules:

- Switch on `tag`; no boolean state soup.
- A user action creates one `BufEvent`.
- A backend response creates one state transition.
- UI rendering must be deterministic from state.

### 5.4 API Client

The API client is the only place allowed to use `fetch`.

Required behavior:

- Add `trace_id`, `scenario_id`, and `world_url`.
- Set `Content-Type: application/json`.
- Apply timeout.
- Parse the BUF response envelope.
- Never throw raw transport errors to components; convert to `BufError`.

Retry policy:

- Retry only network timeouts and HTTP 502/503/504.
- Maximum two retries.
- Never retry a non-idempotent action unless the event contains an idempotency key.

### 5.5 Frontend Tests

Required tests:

- Contract tests: generated TS types match backend schema examples.
- Interaction tests: each BDD scenario maps to a state-machine path.
- API client tests: trace and error envelopes are preserved.
- E2E smoke tests: one happy path and one user-visible failure path per P1 story.

Frontend tests must not mock business truth. They may mock backend envelopes.

## 6. Backend Python Standard

### 6.1 Python Mode

Required posture:

- Python 3.13.
- Type hints on all public functions.
- `from __future__ import annotations` in all backend modules.
- Pydantic models at API and contract boundaries.
- No untyped dicts across morphism boundaries.
- pytest for tests.

### 6.2 Result Type

Morphism functions return an explicit result object. They do not leak framework exceptions.

```python
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")

@dataclass(frozen=True)
class BufError:
    code: str
    message: str
    layer: str
    fault_owner: str
    bdd_ref: str
    workflow_ref: str | None
    morphism_ref: str | None
    input_set: str | None
    retryable: bool
    details: dict[str, object]

@dataclass(frozen=True)
class BufResult(Generic[T]):
    ok: bool
    data: T | None
    error: BufError | None
```

### 6.3 Morphism Shape

Each morphism module follows one shape:

```python
from __future__ import annotations

MORPHISM_ID = "submit-approval"
WORLD_URL = "buf://world/workflow/function/submit-approval"

def match_input_set(input: SubmitApprovalInput) -> InputSetName:
    ...

def map_normal(input: SubmitApprovalInput, ctx: MorphismContext) -> BufResult[ApprovalCommand]:
    ...

def map_invalid_actor(input: SubmitApprovalInput, ctx: MorphismContext) -> BufResult[ApprovalCommand]:
    ...

def execute(input: SubmitApprovalInput, ctx: MorphismContext) -> BufResult[ApprovalResult]:
    input_set = match_input_set(input)
    ...
```

Rules:

- `match_input_set` is deterministic.
- Input-set guards are ordered and tested.
- Every mapper returns `BufResult`.
- Side effects are called through `effects/` ports only.
- A morphism cannot call another morphism directly; workflows compose morphisms.

### 6.4 Workflow Shape

Workflows compose morphisms and own execution order.

```python
WORKFLOW_ID = "approval-submit"
ENTRY_WORLD_URL = "buf://world/workflow/function/submit-approval"

STEPS = [
    "validate-actor",
    "load-approval",
    "normalize-approval-input",
    "apply-approval-policy",
    "persist-approval-status",
    "emit-approval-audit",
]
```

Rules:

- Workflow edges declare `sequence`, `branch`, `parallel`, or `compensation`.
- Workflow engine creates a span per step.
- A workflow stops on non-retryable `BufError`.
- Compensation runs in reverse order for completed side-effecting steps.
- Workflow context is immutable between steps; each step returns a new context.

### 6.5 Effects

Effects are the only modules allowed to touch external systems.

Effect categories:

- `persistence`: database writes and reads.
- `outbox`: reliable event publishing.
- `audit`: append-only audit records.
- `external`: third-party services.

Rules:

- Every effect accepts `trace_id` and idempotency key.
- Every effect returns typed result or typed error.
- Effects do not decide business policy.
- Effects must be integration-tested against realistic adapters or explicit fakes.

## 7. Fault Isolation

### 7.1 Layer Ownership

| Layer | Fault owner | Typical error codes |
| --- | --- | --- |
| BDD | product/spec | `BDD_AMBIGUOUS`, `BDD_ACCEPTANCE_MISSING` |
| Frontend | frontend | `FE_STATE_INVALID`, `FE_CONTRACT_MISMATCH`, `FE_TRANSPORT_TIMEOUT` |
| API | backend-api | `API_SCHEMA_INVALID`, `API_AUTH_REQUIRED` |
| Workflow | backend-workflow | `WORKFLOW_STEP_FAILED`, `WORKFLOW_COMPENSATION_FAILED` |
| Morphism | backend | `MORPHISM_INPUT_INVALID`, `MORPHISM_MAPPING_FAILED` |
| Effect | backend-infra | `EFFECT_PERSISTENCE_FAILED`, `EFFECT_OUTBOX_FAILED` |
| World URL | architecture | `WORLD_URL_UNKNOWN`, `WORLD_URL_DUPLICATE` |

### 7.2 Error Requirements

Every error must include:

- `trace_id`
- `scenario_id`
- `world_url`
- `layer`
- `fault_owner`
- `workflow_ref`
- `morphism_ref`
- `input_set` when applicable
- `retryable`
- user-safe `message`

No layer may return a bare string error.

### 7.3 Isolation Rules

- Frontend transport failure does not mutate backend state.
- Backend morphism failure returns before side effects unless the failure happens inside an effect.
- Effect failure records a failed step and triggers compensation where defined.
- Unknown world URL fails before workflow execution.
- Contract mismatch fails at API boundary.
- BDD ambiguity fails before implementation planning.

## 8. Traceability

Traceability is a first-class artifact.

Required link chain:

```text
BddScenario -> FrontendEvent -> WorldUrl -> ApiRoute -> Workflow -> Morphism -> InputSet -> Test -> SourceFile
```

Minimum traceability record:

```yaml
id: trace-approval-submit-normal
bdd: BDD-APPROVAL-001
frontend_event: approval.submit.clicked
world_url: buf://world/workflow/function/submit-approval
api_route: POST /api/world-functions/execute
workflow: approval-submit
morphism: submit-approval
input_set: normal
tests:
  - frontend/src/tests/interaction/approval-submit.test.ts
  - backend/tests/morphism/test_submit_approval.py
  - backend/tests/workflow/test_approval_submit.py
source:
  - frontend/src/interactions/dispatch.ts
  - backend/src/buf_backend/morphisms/approval/submit_approval.py
```

Release rule: no P1 scenario may ship without this chain.

## 9. Test Standard

### 9.1 Test Pyramid

Required layers:

1. BDD review tests: scenarios are complete and free of implementation details.
2. Contract tests: Node and Python accept the same envelopes and schemas.
3. Frontend interaction tests: BDD paths map to state-machine transitions.
4. Morphism tests: every input set has tests.
5. Workflow tests: step ordering, branch, compensation, and failure behavior.
6. API integration tests: request envelope to response envelope.
7. E2E smoke tests: user path through Node frontend and Python backend.

### 9.2 Morphism Test Matrix

Every morphism must have:

| Test type | Required |
| --- | --- |
| normal input set | yes |
| invalid input set | yes |
| boundary input set | yes |
| legacy or bug-derived input set | yes when known |
| overlapping input-set priority | yes when guards overlap |
| side-effect success | yes when side effects exist |
| side-effect failure | yes when side effects exist |
| idempotency duplicate | yes for commands |
| compensation | yes when compensation exists |

### 9.3 Test Naming

Python:

```text
test_<morphism_id>__<input_set>__<expected_result>
test_<workflow_id>__<failure_step>__compensates
```

TypeScript:

```text
<scenario-id>.<event>.<expected-state>.test.ts
```

### 9.4 CI Gates

CI must fail when:

- Any P1 BDD lacks traceability.
- Any world URL reference is unknown.
- Any morphism lacks normal/invalid/boundary input-set tests.
- Any workflow node lacks a morphism reference.
- Frontend contract examples differ from backend schema examples.
- Any error response lacks trace fields.

## 10. API Route Standard

Use one generic function execution route for v1:

```text
POST /api/world-functions/execute
```

Rationale:

- The canonical function is `world_url`, not the HTTP route.
- A single route simplifies contract testing.
- Function routing happens by world URL registry.

The route must:

- Validate request envelope.
- Resolve `world_url`.
- Run the matching workflow.
- Return response envelope.
- Never return framework-native error payloads.

Feature-specific REST routes may be added later only as projections over world URLs.

## 11. Prohibited Patterns

Frontend:

- Component calls multiple endpoints to assemble business truth.
- Component interprets backend error codes into new business rules.
- Local storage used as source of truth for domain state.
- Silent retry of command events without idempotency key.

Backend:

- Morphism imports API route modules.
- Workflow imports frontend concepts.
- Mapper mutates external systems directly.
- Input-set handling implemented as undocumented nested `if`.
- Catch-all exception hides `workflow_ref`, `morphism_ref`, or `input_set`.
- Tests assert only HTTP status without envelope and trace assertions.

## 12. Minimum Definition of Done

A Node/Python BUF feature is done only when:

- BDD scenarios exist.
- World URLs are registered.
- Frontend events map to BDD scenarios.
- API envelope examples exist.
- Workflow exists and references morphisms.
- Each morphism has input sets and tests.
- Errors include traceability fields.
- Contract tests pass in Node and Python.
- E2E smoke test covers one success and one failure path.
