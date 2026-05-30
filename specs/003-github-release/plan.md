# Implementation Plan: Publish BUF Kit to GitHub

**Branch**: `main` | **Date**: 2026-05-31 | **Spec**: `specs/003-github-release/spec.md`

## Summary

Prepare BUF Kit for public GitHub release as `buf-kit` under Apache-2.0 with validation CI and release notes for `v0.1.0`.

## Technical Context

Repository: `buf-kit`

Visibility: public

License: Apache-2.0

Version: `v0.1.0`

Branch: `main`

Release: GitHub Release `v0.1.0`

CI: GitHub Actions running `make validate`

## Constitution Check

- [x] BDD captures the user-visible release workflow.
- [x] World URL identifies the GitHub publish function.
- [x] Morphism describes release preparation and publishing.
- [x] Workflow composes validation, commit, push, tag, and release steps.
- [x] Traceability links release files, CI, and release notes.

## Project Structure

```text
.github/
├── workflows/validate.yml
├── ISSUE_TEMPLATE/
└── pull_request_template.md

README.md
LICENSE
NOTICE
CHANGELOG.md
CONTRIBUTING.md
SECURITY.md
RELEASE_NOTES/v0.1.0.md
```

## Release Steps

1. Prepare repository metadata and documentation.
2. Run `make validate`.
3. Commit release preparation.
4. Create public GitHub repo `buf-kit`.
5. Push `main`.
6. Tag `v0.1.0`.
7. Create GitHub Release from `RELEASE_NOTES/v0.1.0.md`.

## Blocker

The local `gh` CLI is not installed. Creating the remote repository and GitHub Release requires either a remote repo URL or an authenticated GitHub CLI/API path.
