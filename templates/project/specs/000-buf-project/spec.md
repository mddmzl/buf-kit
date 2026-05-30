# Feature Specification: __PROJECT_NAME__ BUF Integration

## Purpose

This project uses BUF to separate user risk from backend truth:

- Project BDD captures user-visible behavior and acceptance risk.
- World URLs identify canonical realities and functions.
- Python morphisms capture backend mappings, data diversity, and bug-derived branches.
- Workflows compose morphisms.
- Traceability links BDD, frontend events, world URLs, workflows, morphisms, tests, and source.

## First Review

1. Replace the sample BDD in `buf/bdd/approval-submit.feature` with a real P1 user flow.
2. Replace sample world URLs in `buf/world-refs.yaml` with project references.
3. Replace sample morphism and workflow files only after deciding whether a shared BUF registry morphism already exists.
4. Keep `buf/traceability.yaml` complete for every P1 scenario.
