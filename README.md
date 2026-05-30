# BUF Kit

BUF Kit is a spec-first framework for turning vibe-coding ideas into reviewable, traceable engineering artifacts.

BUF separates a product request into three boundaries:

- **BDD** captures user-visible behavior, acceptance criteria, and requirement risk.
- **World URLs** identify canonical physical realities, resources, functions, policies, and events.
- **Morphisms** define backend functional mappings, input sets, data diversity, error handling, effects, and compensation.

It also provides a concrete Node/Python runtime standard:

- **Node.js 24 LTS + TypeScript** as the frontend interaction shell.
- **Python 3.13** as the backend morphism and workflow kernel.
- A cross-language BUF envelope for traceability and fault isolation.

## Chinese Summary

BUF Kit 是一个面向 vibe coding 的规格优先框架。它把前端用户风险收束到 BDD，把唯一真实和功能身份收束到 world URL，把后端数据分叉、bug 风险和真实功能映射收束到态射。项目提供 spec-kit 风格文档、Codex skill、项目初始化模板、registry 骨架和 Node/Python 运行时规范。

## Quick Start

Validate this kit:

```bash
make validate
```

Install the Codex skill:

```bash
make install-skill
```

Initialize BUF in another project:

```bash
make init PROJECT=/path/to/your-project
make validate PROJECT=/path/to/your-project
```

Use `FORCE=1` to overwrite existing generated files:

```bash
make init PROJECT=/path/to/your-project FORCE=1
make install-skill FORCE=1
```

## What Is Included

```text
.specify/                 BUF constitution
docs/                     Architecture and Node/Python runtime standard
skills/buf-spec-kit/      Codex skill for BUF workflows
specs/                    Spec-kit style feature specifications
templates/project/        Project initialization scaffold
registry/                 World URL, morphism, schema, and fixture catalogs
scripts/                  init, install-skill, and validate tools
Makefile                  Stable command entry points
```

## Core Workflow

1. Write project-specific BDD for user-visible risk.
2. Register or reference canonical world URLs.
3. Define backend morphisms with explicit input sets.
4. Compose morphisms into workflows.
5. Maintain traceability:

```text
BddScenario -> FrontendEvent -> WorldUrl -> ApiRoute -> Workflow -> Morphism -> InputSet -> Test -> SourceFile
```

## Commands

```bash
make validate
make init PROJECT=/path/to/project
make validate PROJECT=/path/to/project
make install-skill
```

## Documentation

- [BUF Architecture](docs/buf-architecture.md)
- [Node/Python Runtime Standard](docs/node-python-runtime-standard.md)
- [BUF Constitution](.specify/memory/constitution.md)
- [Runtime Envelope Contract](specs/002-node-python-runtime/contracts/runtime-envelope.schema.yaml)
- [v0.1.0 Release Notes](RELEASE_NOTES/v0.1.0.md)

## License

Apache License 2.0. See [LICENSE](LICENSE).
