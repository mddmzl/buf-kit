# Data Model: BUF Core

## Entity: BddScenario

Represents a user-visible behavior specification.

Fields:

- `id`: Stable scenario id.
- `feature`: Feature name.
- `story`: User story id.
- `given`: Ordered list of preconditions.
- `when`: Primary user action.
- `then`: Ordered list of expected observable results.
- `risk_notes`: User requirement risks captured by this scenario.
- `clarifications`: Open questions marked as `NEEDS CLARIFICATION`.
- `world_url_refs`: World URLs referenced by the scenario.

Validation:

- Must include at least one Given, one When, and one Then.
- Must not include implementation-only nouns such as table, class, queue, or cache unless they are user-visible concepts.

## Entity: WorldUrl

Represents canonical identity.

Fields:

- `url`: Canonical identity, e.g. `buf://world/workflow/function/submit-approval`.
- `domain`: Business or system domain.
- `kind`: One of `physical`, `data`, `function`, `policy`, `event`.
- `stable_id`: Stable path-like identifier inside the domain and kind.
- `owner`: Responsible team or person.
- `lifecycle`: `draft`, `active`, `deprecated`, or `retired`.
- `version_policy`: Compatibility and migration rule.
- `runtime_projections`: Optional runtime HTTP/API/file projections.

Validation:

- `url` must be unique.
- Canonical identity must not change when runtime projections change.
- Duplicate semantic identity must be reviewed before activation.

## Entity: Morphism

Represents an actual functional mapping.

Fields:

- `id`: Stable morphism id.
- `world_url`: Function world URL.
- `source`: Source object or input world URL.
- `target`: Target object or output world URL.
- `signature`: Human-readable mapping signature, e.g. `submitApproval: ApprovalInputSet -> ApprovalResult`.
- `input_sets`: Ordered list of InputSet definitions.
- `outputs`: Named output variants.
- `errors`: Named error variants.
- `effects`: Side effects such as writes, events, and external calls.
- `idempotency`: Idempotency key and duplicate handling.
- `compensation`: Optional compensation morphism.
- `observability`: Trace, log, metric, and audit fields.

Validation:

- Must include normal, invalid, and boundary input sets.
- Every input set must reference a mapper or rejection path.
- Side-effecting morphisms must declare idempotency.

## Entity: InputSet

Represents a named input domain for a morphism.

Fields:

- `name`: Input set name.
- `priority`: Matching priority when multiple guards match.
- `guard`: Predicate deciding membership.
- `schema`: Expected input shape.
- `mapper`: Mapping or rejection strategy.
- `error_behavior`: Error returned or fallback behavior.
- `examples`: Representative inputs.

Validation:

- Guards must be deterministic.
- Priority must resolve overlapping guards.
- Boundary and bug-derived input sets must include examples.

## Entity: Workflow

Represents a directed composition of morphisms.

Fields:

- `id`: Stable workflow id.
- `entry_world_url`: Function world URL that starts the workflow.
- `bdd_refs`: BDD scenarios that motivate the workflow.
- `nodes`: Morphism invocation nodes.
- `edges`: Directed edges with `sequence`, `branch`, `parallel`, or `compensation` semantics.
- `context`: Values passed across nodes.
- `failure_policy`: Retry, fallback, suspension, or compensation behavior.

Validation:

- Every node must reference a morphism.
- Every edge must declare semantics.
- Any cycle must declare a termination condition.

## Entity: TraceabilityLink

Represents bidirectional artifact linkage.

Fields:

- `id`: Stable link id.
- `from_type`: Artifact type.
- `from_ref`: Artifact identifier.
- `to_type`: Artifact type.
- `to_ref`: Artifact identifier.
- `reason`: Why the link exists.
- `impact`: Expected impact when either side changes.

Validation:

- Every P1 BDD scenario must link to at least one world URL, workflow, morphism, contract, and test.
- Link targets must resolve before release.
