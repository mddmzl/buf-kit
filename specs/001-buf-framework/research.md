# Research: BUF BDD/World URL/Morphism Framework

## Decision 1: Use spec-kit layout without requiring CLI installation

**Decision**: Create `.specify/memory/constitution.md` and `specs/001-buf-framework/` artifacts manually in spec-kit style.

**Rationale**: The current deliverable is a conceptual framework, documentation, and skill. Requiring a CLI would add setup friction before the domain model is stable.

**Alternatives Considered**:

- Install and run spec-kit CLI: rejected for v1 because the user asked for generated artifacts, not a bootstrapped application.
- Use a custom folder structure only: rejected because spec-kit conventions improve agent readability.

## Decision 2: Treat world URL as canonical identity, not runtime route

**Decision**: Use `buf://world/{domain}/{kind}/{stable-id}` as the canonical format and allow HTTP URLs to be runtime projections.

**Rationale**: Physical realities and functions need stable identity across refactors, route versioning, database migrations, and service splits.

**Alternatives Considered**:

- Use HTTP URL as canonical identity: rejected because runtime access paths change too often.
- Use opaque UUID only: rejected because it loses semantic readability for humans and agents.

## Decision 3: Put data diversity and bug boundaries inside morphisms

**Decision**: Require every morphism to declare multiple named input sets, each with guard, schema, mapper, priority, and error behavior.

**Rationale**: A universal morphism is only maintainable when its variation points are explicit. Hidden conditionals in code make AI-generated changes risky and hard to audit.

**Alternatives Considered**:

- Put edge cases in BDD: rejected because BDD should cover user-visible behavior, not every internal data representation.
- Put all handling in workflow branches: rejected because data normalization belongs to the function mapping itself.

## Decision 4: Use workflows to organize backend capability

**Decision**: Represent backend behavior as directed workflows of morphism invocations.

**Rationale**: Workflows provide composition, compensation, and traceability while preserving small morphism boundaries.

**Alternatives Considered**:

- Use endpoint lists: rejected because endpoints do not express composition.
- Use full category-theory notation: rejected for v1 because it increases cognitive load without improving implementation reliability.

## Decision 5: Traceability is mandatory

**Decision**: Require links from BDD Scenario to WorldUrl, Workflow, Morphism, Contract, Test, and Implementation.

**Rationale**: BUF is meant to make AI coding safer. Without traceability, the agent cannot assess impact when requirements, data, or code change.

**Alternatives Considered**:

- Keep traceability informal in prose: rejected because release gates need machine-readable links.
