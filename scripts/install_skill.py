#!/usr/bin/env python3
from __future__ import annotations

import argparse
import os
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_SKILL = ROOT / "skills" / "buf-spec-kit"


def default_skill_dir() -> Path:
    codex_home = os.environ.get("CODEX_HOME")
    if codex_home:
        return Path(codex_home).expanduser() / "skills"
    return Path.home() / ".codex" / "skills"


def main() -> int:
    parser = argparse.ArgumentParser(description="Install the BUF Codex skill.")
    parser.add_argument("--dest", help="Destination skills directory")
    parser.add_argument("--force", action="store_true", help="Replace an existing installed skill")
    args = parser.parse_args()

    dest_root = Path(args.dest).expanduser().resolve() if args.dest else default_skill_dir()
    dest = dest_root / SOURCE_SKILL.name

    if dest.exists():
        if not args.force:
            print(f"Skill already exists: {dest}")
            print("Pass FORCE=1 to replace it.")
            return 1
        shutil.rmtree(dest)

    dest_root.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE_SKILL, dest)
    print(f"Installed BUF skill to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
