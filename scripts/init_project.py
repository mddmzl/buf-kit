#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = ROOT / "templates" / "project"


def copy_file(src: Path, dst: Path, *, force: bool, project_name: str) -> bool:
    if dst.exists() and not force:
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    text = src.read_text(encoding="utf-8")
    text = text.replace("__PROJECT_NAME__", project_name)
    dst.write_text(text, encoding="utf-8")
    return True


def copy_tree(src_root: Path, dst_root: Path, *, force: bool, project_name: str) -> tuple[int, int]:
    written = 0
    skipped = 0
    for src in sorted(src_root.rglob("*")):
        if src.is_dir():
            continue
        rel = src.relative_to(src_root)
        if copy_file(src, dst_root / rel, force=force, project_name=project_name):
            written += 1
        else:
            skipped += 1
    return written, skipped


def copy_canonical_docs(project: Path, *, force: bool) -> tuple[int, int]:
    mappings = {
        ROOT / ".specify" / "memory" / "constitution.md": project / ".specify" / "memory" / "constitution.md",
        ROOT / "docs" / "buf-architecture.md": project / "buf" / "docs" / "buf-architecture.md",
        ROOT / "docs" / "node-python-runtime-standard.md": project / "buf" / "docs" / "node-python-runtime-standard.md",
        ROOT / "specs" / "002-node-python-runtime" / "contracts" / "runtime-envelope.schema.yaml": project
        / "buf"
        / "contracts"
        / "runtime-envelope.schema.yaml",
    }
    written = 0
    skipped = 0
    for src, dst in mappings.items():
        if dst.exists() and not force:
            skipped += 1
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dst)
        written += 1
    return written, skipped


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize BUF artifacts in another project.")
    parser.add_argument("--project", required=True, help="Target project directory")
    parser.add_argument("--force", action="store_true", help="Overwrite existing files")
    args = parser.parse_args()

    project = Path(args.project).expanduser().resolve()
    project.mkdir(parents=True, exist_ok=True)
    project_name = project.name

    template_written, template_skipped = copy_tree(
        TEMPLATE_DIR,
        project,
        force=args.force,
        project_name=project_name,
    )
    docs_written, docs_skipped = copy_canonical_docs(project, force=args.force)

    for directory in [
        project / "buf" / "bdd",
        project / "buf" / "morphisms",
        project / "buf" / "workflows",
        project / "buf" / "fixtures",
        project / "buf" / "registry" / "world-urls",
        project / "buf" / "registry" / "morphisms",
    ]:
        directory.mkdir(parents=True, exist_ok=True)

    print(f"Initialized BUF in {project}")
    print(f"  written: {template_written + docs_written}")
    print(f"  skipped: {template_skipped + docs_skipped}")
    if template_skipped + docs_skipped:
        print("  existing files were kept; pass FORCE=1 to overwrite")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
