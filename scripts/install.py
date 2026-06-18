#!/usr/bin/env python3
"""Install embedded skill modules into a Codex skills directory."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def copy_tree(src: Path, dst: Path) -> None:
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--target",
        default=str(Path.home() / ".codex" / "skills"),
        help="Codex skills directory",
    )
    parser.add_argument(
        "--replace",
        action="store_true",
        help="Replace existing installed skill directories with the same names",
    )
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    target = Path(args.target).expanduser()
    target.mkdir(parents=True, exist_ok=True)

    installed = []
    for skill in sorted((root / "skills").iterdir()):
        if not skill.is_dir():
            continue
        destination = target / skill.name
        if destination.exists() and not args.replace:
            raise SystemExit(f"{destination} already exists; rerun with --replace to overwrite it")
        copy_tree(skill, destination)
        copy_tree(root / "shared", destination / "shared")
        installed.append(str(destination))

    print("\n".join(installed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
