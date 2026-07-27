#!/usr/bin/env python3
"""Install embedded skill modules into a Codex skills directory."""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import uuid
from pathlib import Path

sys.dont_write_bytecode = True

from validate_repo import validate


def remove_managed_path(path: Path) -> None:
    """Remove a path created or selected by this installer."""

    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def validate_target(target: Path, source_root: Path) -> None:
    if target == Path(target.anchor):
        raise SystemExit("refusing to install directly into a filesystem root")
    if target == source_root or source_root in target.parents:
        raise SystemExit("refusing to install into the source tree")


def stage_skill(skill: Path, shared: Path, stage_root: Path) -> Path:
    staged = stage_root / skill.name
    shutil.copytree(skill, staged)
    shutil.copytree(shared, staged / "shared")
    return staged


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
    target = Path(args.target).expanduser().resolve(strict=False)
    validate_target(target, root)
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
    transaction_id = uuid.uuid4().hex
    stage_root = target / f".embedskills-stage-{transaction_id}"
    backup_root = target / f".embedskills-backup-{transaction_id}"
    promoted: list[Path] = []
    backed_up: list[tuple[Path, Path]] = []

    try:
        stage_root.mkdir()
        for skill in skills:
            stage_skill(skill, root / "shared", stage_root)

        if args.replace:
            backup_root.mkdir()
            for skill in skills:
                destination = target / skill.name
                if destination.exists() or destination.is_symlink():
                    backup = backup_root / skill.name
                    os.replace(destination, backup)
                    backed_up.append((destination, backup))

        for skill in skills:
            destination = target / skill.name
            os.replace(stage_root / skill.name, destination)
            promoted.append(destination)
    except Exception:
        for destination in promoted:
            remove_managed_path(destination)
        for destination, backup in reversed(backed_up):
            if backup.exists() or backup.is_symlink():
                os.replace(backup, destination)
        raise
    finally:
        remove_managed_path(stage_root)
        remove_managed_path(backup_root)

    installed = [str(target / skill.name) for skill in skills]

    print("\n".join(installed))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
