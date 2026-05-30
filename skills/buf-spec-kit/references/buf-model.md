# BUF Model Reference

## Core Boundary

BUF separates a feature into three artifact families:

| Family | Owns | Does not own |
| --- | --- | --- |
| BDD | User-visible interaction, acceptance, business ambiguity, requirement risk | Storage, classes, internal algorithms, data cleanup, retries |
| World URL | Canonical identity for physical realities, functions, policies, events | Runtime routing details, temporary query state |
| Morphism | Actual function mapping, input/output sets, data variation, bug boundaries, side effects | User-facing requirement wording |

## Canonical World URL

Default format:

```text
buf://world/{domain}/{kind}/{stable-id}
```

Allowed `kind` values:

- `physical`: durable real-world or system-world object
- `data`: logical data resource
- `function`: callable capability
- `policy`: rule or governance object
- `event`: meaningful state transition or emitted fact

Example:

```text
buf://world/workflow/physical/approval/A-1001
buf://world/workflow/function/submit-approval
buf://world/workflow/policy/approval-submit-policy
buf://world/workflow/event/approval-submitted
```

## Morphism Minimum Fields

```yaml
id: submit-approval
world_url: buf://world/workflow/function/submit-approval
signature: submitApproval: ApprovalInputSet -> ApprovalResult
input_sets:
  - name: normal
    priority: 10
    guard: approval exists and actor can approve
    mapper: mapNormalApproval
    error_behavior: none
  - name: invalid_actor
    priority: 20
    guard: actor cannot approve
    mapper: rejectPermission
    error_behavior: permission_denied
  - name: legacy_status
    priority: 30
    guard: status uses legacy enum
    mapper: normalizeLegacyStatusThenSubmit
    error_behavior: invalid_legacy_state
outputs:
  approved: ApprovalResult.approved
  rejected: ApprovalResult.rejected
errors:
  permission_denied: actor lacks approval permission
  conflict: approval changed during submission
effects:
  - update approval status
  - append audit event
idempotency:
  key: approval_id + actor_id + request_id
  duplicate_behavior: return previous result
compensation: revert-approval-status
```

## Workflow Pattern

Use workflows to compose morphisms:

```text
validateActor -> loadApproval -> normalizeInput -> applyPolicy -> persistStatus -> emitAuditEvent
```

Each edge must declare one semantic type:

- `sequence`
- `branch`
- `parallel`
- `compensation`

## Spec-Kit Artifact Map

| File | BUF contents |
| --- | --- |
| `.specify/memory/constitution.md` | Non-negotiable BUF principles and gates |
| `spec.md` | User stories, BDD scenarios, edge cases, success criteria |
| `plan.md` | Technical approach, gates, project structure |
| `research.md` | Decisions and alternatives |
| `data-model.md` | BddScenario, WorldUrl, Morphism, InputSet, Workflow, TraceabilityLink |
| `contracts/` | YAML/OpenAPI/JSON Schema for artifacts |
| `quickstart.md` | Manual or automated validation flow |
| `tasks.md` | Story-grouped implementation and validation tasks |

## Node/Python Runtime Standard

When the user asks for a concrete BUF runtime:

- Use Node.js 24 LTS + TypeScript as the frontend interaction shell.
- Use Python 3.13 as the backend morphism/workflow kernel.
- Keep Python 3.14 as an upgrade lane after dependency and CI proof.
- Use a single v1 route: `POST /api/world-functions/execute`.
- Treat `world_url` as canonical function identity.

Frontend owns:

- BDD scenario to user event mapping.
- State machine transitions.
- API envelope construction.
- User-visible rendering and error display.

Backend owns:

- Runtime contract validation.
- Morphism input-set matching.
- Workflow composition.
- Effect ports.
- Fault isolation and compensation.

Required runtime traceability chain:

```text
BddScenario -> FrontendEvent -> WorldUrl -> ApiRoute -> Workflow -> Morphism -> InputSet -> Test -> SourceFile
```

Required error fields:

- `trace_id`
- `scenario_id`
- `world_url`
- `layer`
- `fault_owner`
- `workflow_ref`
- `morphism_ref`
- `input_set`
- `retryable`

## Project Adoption Workflow

Use these commands from the BUF kit repository:

```bash
make init PROJECT=/path/to/project
make validate PROJECT=/path/to/project
make install-skill
```

`make init` installs a project-local BUF scaffold:

```text
buf/
├── bdd/
├── world-refs.yaml
├── workflows/
├── morphisms/
├── fixtures/
├── traceability.yaml
├── docs/
└── contracts/
```

Adoption rule:

- Keep project-specific user risk in project BDD.
- Reference shared backend truth through canonical world URLs.
- Add project-specific data diversity as morphism input sets where the function identity is the same.
- Create a new world URL only when the business semantics are genuinely different.
- Run validation before asking an agent to implement code.
