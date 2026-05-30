# Quickstart: Validate BUF Artifacts

This quickstart validates the generated BUF specification before runtime implementation.

## 1. Validate BDD Boundary

Open `specs/001-buf-framework/spec.md`.

Check:

- Each user story has acceptance scenarios.
- Scenarios use Given/When/Then.
- Business uncertainty is marked as `NEEDS CLARIFICATION`.
- Scenario text does not depend on class names, table names, cache names, or algorithms.

Expected result: BDD captures user-visible risk only.

## 2. Validate World URL Identity

Open `docs/buf-architecture.md` and `specs/001-buf-framework/data-model.md`.

Check:

- Canonical world URL format is defined.
- Physical realities and functions can be represented.
- Runtime HTTP URL is treated as projection, not identity.
- Duplicate identity risk has a gate.

Expected result: a stable object or function can be named once and referenced everywhere.

## 3. Validate Morphism Coverage

Open `specs/001-buf-framework/contracts/buf-core.schema.yaml`.

Check:

- Morphism has `input_sets`, `outputs`, `errors`, `effects`, and `observability`.
- Input sets have `guard`, `mapper`, `priority`, and examples.
- Side-effecting morphisms require idempotency and compensation.

Expected result: data diversity and bug boundaries have a defined home.

## 4. Validate Workflow Composition

Check the Workflow schema and architecture examples.

Expected workflow shape:

```text
validateActor -> loadApproval -> normalizeInput -> applyPolicy -> persistStatus -> emitAuditEvent
```

Expected result: backend behavior is organized as morphism composition.

## 5. Validate Traceability

For one scenario, create or inspect links:

```text
BddScenario -> WorldUrl -> Workflow -> Morphism -> Contract -> Test -> SourceFile
```

Expected result: changing a scenario can identify impacted implementation artifacts.
