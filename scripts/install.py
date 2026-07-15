#!/usr/bin/env python3
"""Install embedded skill modules into a Codex skills directory."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from validate_repo import validate


def copy_tree(src: Path, dst: Path) -> None:
    if dst.is_symlink() or dst.is_file():
        dst.unlink()
    elif dst.is_dir():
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
    validation_errors = validate(root)
    if validation_errors:
        rendered = "\n".join(validation_errors)
        raise SystemExit(f"refusing to install an invalid skill pack:\n{rendered}")
    skills = sorted(skill for skill in (root / "skills").iterdir() if skill.is_dir())

    conflicts = [
        target / skill.name
        for skill in skills
        if (target / skill.name).exists() or (target / skill.name).is_symlink()
    ]
    if conflicts and not args.replace:
        rendered = "\n".join(str(path) for path in conflicts)
        raise SystemExit(
            "installation would be partial because these destinations already exist:\n"
            f"{rendered}\nrerun with --replace only if overwriting all listed skills is intended"
        )

    target.mkdir(parents=True, exist_ok=True)

    installed = []
    for skill in skills:
        destination = target / skill.name
        copy_tree(skill, destination)
        copy_tree(root / "shared", destination / "shared")
        installed.append(str(destination))

    print("\n".join(installed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
