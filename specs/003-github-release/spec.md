# Feature Specification: Publish BUF Kit to GitHub

**Feature Branch**: `main`  
**Created**: 2026-05-31  
**Status**: Draft  
**Input**: Publish BUF Kit as a public GitHub repository named `buf-kit`, licensed Apache-2.0, with version `v0.1.0`, branch `main`, GitHub Release `v0.1.0`, and an English README with a Chinese summary.

## User Scenarios & Testing

### User Story 1 - Discover and install BUF Kit (Priority: P1)

An engineer finds the GitHub repository and can understand what BUF is, how to validate it, how to install the skill, and how to initialize BUF in another project.

**Independent Test**: Read `README.md` and run the documented commands locally.

**Acceptance Scenarios**:

1. **Given** a new visitor opens the repository, **When** they read the README, **Then** they see the BUF purpose, project structure, install commands, and validation commands.
2. **Given** a user wants Chinese context, **When** they read the README, **Then** they see a concise Chinese summary.
3. **Given** a user wants to install the skill, **When** they run `make install-skill`, **Then** the `buf-spec-kit` skill is installed.

### User Story 2 - Validate release quality (Priority: P1)

Maintainers can validate all specs, templates, registry entries, YAML files, and skill metadata before release.

**Independent Test**: Run `make validate`.

**Acceptance Scenarios**:

1. **Given** the repository is checked out, **When** CI runs `make validate`, **Then** validation passes.
2. **Given** a YAML contract becomes invalid, **When** CI runs, **Then** the workflow fails before release.
3. **Given** a skill metadata issue appears, **When** validation runs, **Then** the issue is reported.

### User Story 3 - Publish version v0.1.0 (Priority: P1)

Maintainers can tag and release `v0.1.0` with release notes that explain what is included.

**Independent Test**: Inspect `CHANGELOG.md`, `RELEASE_NOTES/v0.1.0.md`, and Git tag metadata.

**Acceptance Scenarios**:

1. **Given** the release is ready, **When** `v0.1.0` is tagged, **Then** release notes exist and describe the initial BUF kit.
2. **Given** users inspect licensing, **When** they open `LICENSE`, **Then** Apache-2.0 terms are present.

## Requirements

- **FR-001**: Repository MUST include Apache-2.0 `LICENSE`.
- **FR-002**: Repository MUST include English-first `README.md` with a Chinese summary.
- **FR-003**: Repository MUST include `CHANGELOG.md` and `RELEASE_NOTES/v0.1.0.md`.
- **FR-004**: Repository MUST include GitHub Actions CI running `make validate`.
- **FR-005**: Repository MUST include contribution and security guidance.
- **FR-006**: Repository MUST keep GitHub release operations traceable through this spec.

## Traceability

```text
BDD-GITHUB-001 -> buf://world/buf-kit/function/publish-github-release -> github-release-workflow -> publish-github-release -> release files and CI
```

## Success Criteria

- **SC-001**: `make validate` passes locally.
- **SC-002**: CI workflow exists at `.github/workflows/validate.yml`.
- **SC-003**: Release notes for `v0.1.0` exist.
- **SC-004**: Repository metadata files are present.
