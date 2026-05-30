# Data Model: GitHub Release

## Entity: GitHubRepository

- `name`: `buf-kit`
- `visibility`: `public`
- `default_branch`: `main`
- `license`: `Apache-2.0`
- `description`: Spec-first framework for BDD, world URLs, morphisms, workflows, traceability, and Node/Python runtime guidance.

## Entity: Release

- `version`: `v0.1.0`
- `notes`: `RELEASE_NOTES/v0.1.0.md`
- `changelog`: `CHANGELOG.md`
- `tag`: `v0.1.0`

## Entity: PublishWorkflow

- `id`: `github-release-workflow`
- `entry_world_url`: `buf://world/buf-kit/function/publish-github-release`
- `steps`: validate, commit, push, tag, release

## Entity: ReleaseMorphism

- `id`: `publish-github-release`
- `world_url`: `buf://world/buf-kit/function/publish-github-release`
- `input_sets`: local-ready, remote-missing, gh-missing
- `outputs`: released, blocked
