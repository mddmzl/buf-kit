#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORLD_URL_PATTERN = re.compile(r"^buf://world/[^/]+/(physical|data|function|policy|event)/.+$")


class CheckFailure(Exception):
    pass


def fail(message: str) -> None:
    raise CheckFailure(message)


def check_exists(path: Path) -> None:
    if not path.exists():
        fail(f"missing required path: {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def check_no_unfinished_markers(paths: list[Path]) -> None:
    marker = re.compile(r"TODO|\[ \]")
    for base in paths:
        if not base.exists():
            continue
        for path in sorted(base.rglob("*")):
            if path.is_dir() or path.suffix in {".pyc"}:
                continue
            if ".git" in path.parts:
                continue
            text = read(path)
            match = marker.search(text)
            if match:
                fail(f"unfinished marker {match.group(0)!r} in {path}")


def yaml_files() -> list[Path]:
    files: list[Path] = []
    for base in ["specs", "skills", "templates", "registry"]:
        root = ROOT / base
        if root.exists():
            files.extend(sorted(root.rglob("*.yaml")))
            files.extend(sorted(root.rglob("*.yml")))
    return files


def check_yaml_parseable(files: list[Path]) -> None:
    if not files:
        return
    try:
        import yaml  # type: ignore

        for path in files:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        return
    except ModuleNotFoundError:
        pass
    except Exception as exc:  # pragma: no cover - depends on local parser details
        fail(f"yaml parse failed: {exc}")

    code = "require 'yaml'; ARGV.each { |f| YAML.load_file(f) }; puts 'yaml ok'"
    result = subprocess.run(
        ["ruby", "-e", code, *[str(path) for path in files]],
        cwd=ROOT,
        text=True,
        capture_output=True,
    )
    if result.returncode != 0:
        fail(result.stderr.strip() or result.stdout.strip() or "ruby YAML parser failed")


def check_skill() -> None:
    skill = ROOT / "skills" / "buf-spec-kit" / "SKILL.md"
    check_exists(skill)
    text = read(skill)
    if not text.startswith("---\n"):
        fail("skill SKILL.md is missing YAML frontmatter")
    if "name: buf-spec-kit" not in text:
        fail("skill frontmatter must include name: buf-spec-kit")
    if "description:" not in text:
        fail("skill frontmatter must include description")

    validator = Path.home() / ".codex" / "skills" / ".system" / "skill-creator" / "scripts" / "quick_validate.py"
    if validator.exists():
        result = subprocess.run(
            [sys.executable, str(validator), str(skill.parent)],
            cwd=ROOT,
            text=True,
            capture_output=True,
        )
        if result.returncode != 0:
            fail(result.stderr.strip() or result.stdout.strip() or "skill validation failed")


def check_core_files() -> None:
    required = [
        "Makefile",
        "README.md",
        "LICENSE",
        "NOTICE",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "SECURITY.md",
        "RELEASE_NOTES/v0.1.0.md",
        ".github/workflows/validate.yml",
        ".github/pull_request_template.md",
        "docs/buf-architecture.md",
        "docs/node-python-runtime-standard.md",
        ".specify/memory/constitution.md",
        "skills/buf-spec-kit/SKILL.md",
        "skills/buf-spec-kit/references/buf-model.md",
        "specs/001-buf-framework/spec.md",
        "specs/002-node-python-runtime/spec.md",
        "specs/002-node-python-runtime/contracts/runtime-envelope.schema.yaml",
        "templates/project/buf/world-refs.yaml",
        "templates/project/buf/traceability.yaml",
        "registry/world-urls/catalog.yaml",
        "registry/morphisms/catalog.yaml",
    ]
    for rel in required:
        check_exists(ROOT / rel)


def check_runtime_contract() -> None:
    contract = read(ROOT / "specs" / "002-node-python-runtime" / "contracts" / "runtime-envelope.schema.yaml")
    required_terms = [
        "BufRequestEnvelope",
        "BufResponseEnvelope",
        "BufError",
        "trace_id",
        "scenario_id",
        "world_url",
        "fault_owner",
        "workflow_ref",
        "morphism_ref",
        "input_set",
    ]
    for term in required_terms:
        if term not in contract:
            fail(f"runtime contract missing {term}")


def check_world_url_examples() -> None:
    files = [
        ROOT / "specs" / "002-node-python-runtime" / "examples" / "approval-submit.runtime.yaml",
        ROOT / "templates" / "project" / "buf" / "world-refs.yaml",
        ROOT / "registry" / "world-urls" / "catalog.yaml",
    ]
    for path in files:
        if not path.exists():
            continue
        for value in re.findall(r"buf://world/[^\s\"']+", read(path)):
            cleaned = value.rstrip(",]}.)")
            if not WORLD_URL_PATTERN.match(cleaned):
                fail(f"invalid world URL in {path}: {cleaned}")


def check_makefile_targets() -> None:
    text = read(ROOT / "Makefile")
    for target in ["init:", "install-skill:", "validate:"]:
        if target not in text:
            fail(f"Makefile missing target {target}")


def check_project(project: Path) -> None:
    required = [
        ".specify/memory/constitution.md",
        "buf/world-refs.yaml",
        "buf/traceability.yaml",
        "buf/docs/buf-architecture.md",
        "buf/docs/node-python-runtime-standard.md",
        "buf/contracts/runtime-envelope.schema.yaml",
    ]
    for rel in required:
        path = project / rel
        if not path.exists():
            fail(f"initialized project missing {rel}: {project}")


def run(project: Path | None) -> None:
    check_core_files()
    check_makefile_targets()
    check_yaml_parseable(yaml_files())
    check_skill()
    check_no_unfinished_markers([ROOT / ".specify", ROOT / "docs", ROOT / "specs", ROOT / "skills", ROOT / "templates", ROOT / "registry"])
    check_runtime_contract()
    check_world_url_examples()
    if project:
        check_project(project.expanduser().resolve())


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate BUF kit artifacts.")
    parser.add_argument("--project", help="Optional initialized project to validate")
    args = parser.parse_args()

    try:
        run(Path(args.project) if args.project else None)
    except CheckFailure as exc:
        print(f"validate failed: {exc}", file=sys.stderr)
        return 1

    print("BUF validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
