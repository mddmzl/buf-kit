---
name: buf-spec-kit
description: Use when turning a BUF framework idea, feature request, or vague vibe-coding prompt into BDD scenarios, canonical world URLs, morphism definitions, workflow compositions, traceability links, and spec-kit style artifacts such as constitution.md, spec.md, plan.md, data-model.md, contracts, quickstart.md, and tasks.md. Trigger when the user mentions BUF, BDD + URL + morphism, world URL, morphism workflow, data diversity in morphisms, or asks to bound requirement risk in BDD and implementation risk in morphisms.
---

# BUF Spec Kit

## Overview

Use this skill to convert BUF-oriented requests into spec-first artifacts. Keep the three BUF boundaries strict: BDD owns user-visible requirement risk, world URLs own canonical identity, and morphisms own actual functional mapping plus data/bug variation.

For the compact domain model, read `references/buf-model.md` when creating or reviewing BUF artifacts.

## Workflow

1. Extract user-visible behavior into BDD.
   - Write Given/When/Then scenarios for observable behavior.
   - Mark unclear business rules as `NEEDS CLARIFICATION`.
   - Keep storage, classes, queues, retries, algorithms, and dirty-data handling out of BDD.

2. Register world URLs.
   - Bind stable physical realities, logical resources, functions, policies, and events to canonical URLs.
   - Use `buf://world/{domain}/{kind}/{stable-id}` unless the project already defines a compatible convention.
   - Treat HTTP routes and database identifiers as runtime projections, not canonical identity.

3. Define morphisms.
   - Model each backend function as `m: InputSet -> OutputSet`.
   - Require multiple input sets: at minimum normal, invalid, and boundary.
   - Put data diversity, one-off branches, compatibility cases, and known bug risks inside input sets, mappers, error behavior, idempotency, and compensation.
   - Reject vague `any -> any` morphisms.

4. Compose workflows.
   - Organize backend behavior as workflows of morphism calls.
   - Label edges as sequence, branch, parallel, or compensation.
   - Ensure every workflow entry references a function world URL and every node references a morphism.

5. Generate spec-kit artifacts.
   - Put governing principles in `.specify/memory/constitution.md`.
   - Put user stories and BDD in `specs/<feature>/spec.md`.
   - Put technical approach and gates in `specs/<feature>/plan.md`.
   - Put entities in `data-model.md`.
   - Put machine-readable schemas or API contracts in `contracts/`.
   - Put validation flow in `quickstart.md`.
   - Put independently testable tasks in `tasks.md`.

6. Add traceability.
   - Link BDD Scenario -> WorldUrl -> Workflow -> Morphism -> Contract -> Test -> SourceFile.
   - Fail the plan if any P1 story lacks traceability.

7. When generating a concrete Node/Python runtime standard.
   - Use Node.js 24 LTS + TypeScript for the frontend interaction shell.
   - Use Python 3.13 for the backend morphism/workflow kernel.
   - Keep frontend business-free: no policy, no input-set matching, no data repair.
   - Keep backend traceable: morphisms own input sets, workflows own composition, effects own external systems.
   - Require the chain BddScenario -> FrontendEvent -> WorldUrl -> ApiRoute -> Workflow -> Morphism -> InputSet -> Test -> SourceFile.

8. When applying BUF to another project.
   - From the BUF kit repository, run `make init PROJECT=/path/to/project`.
   - In the target project, replace sample BDD, world refs, workflows, morphisms, and traceability with real project artifacts.
   - Keep project-specific user risk in the target project's BDD.
   - Promote reusable backend truth back to the BUF registry as world URLs, morphisms, schemas, and fixtures.
   - Run `make validate PROJECT=/path/to/project` from the BUF kit repository before implementation work.
   - Run `make install-skill` after changing this skill so future Codex sessions use the updated guidance.

## Quality Gates

Apply these gates before implementation planning and again after design:

- **BDD Boundary Gate**: BDD contains user-visible behavior and risks, not implementation details.
- **World URL Identity Gate**: stable nouns and functions have one canonical world URL.
- **Morphism Coverage Gate**: every function world URL has morphisms with input sets, mappers, outputs, errors, effects, and compensation where needed.
- **Workflow Composition Gate**: backend capability is composed as a workflow of morphisms.
- **Traceability Gate**: artifacts can be followed both forward and backward across layers.
- **Runtime Fault-Isolation Gate**: Node/Python calls and errors carry enough trace fields to isolate faults to frontend, API, workflow, morphism, effect, world URL, or BDD.

## Output Style

Prefer concise, reviewable Markdown and YAML. Use examples with real domain nouns from the user's prompt. When a requirement is ambiguous, write the artifact with `NEEDS CLARIFICATION` instead of inventing hidden assumptions.
