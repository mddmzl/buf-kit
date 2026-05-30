# Contributing

Thank you for improving BUF Kit.

## Development Loop

1. Make a focused change.
2. Run validation:

```bash
make validate
```

3. If the change affects project scaffolding, test initialization:

```bash
make init PROJECT=/tmp/buf-kit-smoke
make validate PROJECT=/tmp/buf-kit-smoke
```

4. If the change affects the Codex skill, reinstall it locally:

```bash
make install-skill FORCE=1
```

## Contribution Rules

- Keep BDD focused on user-visible risk.
- Keep world URLs as canonical identities.
- Put data diversity and bug-derived branches into morphism input sets.
- Add or update traceability when changing specs, templates, registry entries, or runtime contracts.
- Do not add generated dependency folders.

## Pull Requests

Pull requests should include:

- What changed.
- Which BUF boundary changed: BDD, world URL, morphism, workflow, traceability, runtime, or tooling.
- Validation output from `make validate`.
