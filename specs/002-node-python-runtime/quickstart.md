# Quickstart: Validate Node/Python BUF Runtime Standard

## 1. Validate Runtime Version Choices

Check `docs/node-python-runtime-standard.md`.

Expected:

- Frontend standard says Node.js 24 LTS + TypeScript.
- Backend standard says Python 3.13 + FastAPI/Pydantic/pytest.
- Python 3.14 is treated as an upgrade lane, not the default.

## 2. Validate Frontend Boundary

Inspect a frontend feature plan or implementation.

Expected:

- User flow is represented as discriminated-union state.
- Backend calls go through one API client.
- Every request includes `trace_id`, `scenario_id`, and `world_url`.
- No component contains backend policy or morphism input-set matching.

## 3. Validate Backend Boundary

Inspect a Python morphism.

Expected:

- Module declares `MORPHISM_ID` and `WORLD_URL`.
- `match_input_set` exists.
- Normal, invalid, and boundary input sets have tests.
- Side effects go through `effects/` ports.

## 3.1 Validate Runtime Fixture

Open `specs/002-node-python-runtime/examples/approval-submit.runtime.yaml`.

Expected:

- Request contains `trace_id`, `scenario_id`, `world_url`, event, actor, payload, and idempotency key.
- Success response links workflow, morphism, and input set.
- Failure response identifies `layer`, `fault_owner`, `morphism_ref`, and `input_set`.
- Traceability lists frontend tests, backend tests, and source files.

## 4. Validate Fault Isolation

Trigger these failures:

- unknown world URL
- invalid actor input set
- effect failure during workflow

Expected:

- Error envelope includes `layer`, `fault_owner`, `workflow_ref`, `morphism_ref`, `input_set`, `trace_id`, and `scenario_id`.
- Unknown world URL fails before workflow execution.
- Effect failure triggers workflow failure policy.

## 5. Validate Tests

Expected minimum tests per P1 feature:

- frontend interaction test
- frontend API client contract test
- Python API envelope contract test
- Python morphism input-set tests
- Python workflow failure test
- E2E success smoke test
- E2E user-visible failure smoke test

## 6. Validate Traceability

For one P1 scenario, verify the chain:

```text
BddScenario -> FrontendEvent -> WorldUrl -> ApiRoute -> Workflow -> Morphism -> InputSet -> Test -> SourceFile
```

Expected:

- Every reference resolves.
- Missing tests fail CI.
