# Data Model: Node/Python BUF Runtime

## Entity: BufEnvelope

Cross-language carrier for requests and responses.

Fields:

- `trace_id`: Required trace id.
- `scenario_id`: BDD scenario id.
- `world_url`: Canonical function world URL.
- `event`: Request-side user event.
- `client_context`: Request-side frontend context.
- `ok`: Response-side success flag.
- `data`: Response-side payload.
- `error`: Response-side `BufError`.
- `links`: Response-side workflow and morphism references.

Validation:

- Requests require `trace_id`, `scenario_id`, `world_url`, and `event`.
- Responses require `trace_id`, `scenario_id`, `world_url`, `ok`, and either `data` or `error`.

## Entity: BufEvent

Frontend user interaction event.

Fields:

- `type`: Event name such as `approval.submit.clicked`.
- `actor`: Actor world URL where available.
- `payload`: User-provided input.
- `idempotency_key`: Required for retryable command events.

Validation:

- Event type must be deterministic and documented in traceability.
- Payload must not contain backend-derived business truth.

## Entity: BufError

Typed fault object.

Fields:

- `code`: Stable error code.
- `message`: User-safe message.
- `layer`: `bdd`, `frontend`, `api`, `workflow`, `morphism`, `effect`, or `world-url`.
- `fault_owner`: Owning team/layer.
- `bdd_ref`: Scenario id.
- `workflow_ref`: Workflow id.
- `morphism_ref`: Morphism id.
- `input_set`: Input set name when applicable.
- `retryable`: Whether automated retry is allowed.
- `details`: Structured diagnostic fields.

Validation:

- No error may omit `layer` or `fault_owner`.
- Morphism errors must include `morphism_ref` and `input_set`.

## Entity: FrontendState

Discriminated union state for a user interaction flow.

Allowed tags:

- `idle`
- `editing`
- `submitting`
- `succeeded`
- `failed`

Validation:

- UI rendering is deterministic from state.
- Backend response maps to one state transition.

## Entity: PythonMorphism

Python module implementing a functional mapping.

Fields:

- `morphism_id`
- `world_url`
- `match_input_set`
- `mappers`
- `execute`
- `tests`

Validation:

- Has normal, invalid, and boundary input-set tests.
- Does not call other morphisms directly.
- Uses effects ports for external systems.

## Entity: PythonWorkflow

Python module composing morphisms.

Fields:

- `workflow_id`
- `entry_world_url`
- `steps`
- `edges`
- `failure_policy`
- `compensation_policy`

Validation:

- Every step references a morphism.
- Every edge has semantics.
- Side-effecting steps define compensation or explicit no-compensation rationale.

## Entity: RuntimeTraceabilityLink

Runtime-level traceability record.

Fields:

- `bdd`
- `frontend_event`
- `world_url`
- `api_route`
- `workflow`
- `morphism`
- `input_set`
- `tests`
- `source`

Validation:

- P1 scenarios require at least one link per success and failure path.
