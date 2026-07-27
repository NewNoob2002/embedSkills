#!/usr/bin/env python3
"""Create or inspect a closed-loop embedded workflow configuration."""

from __future__ import annotations

import argparse
import json
import os
import tempfile
from pathlib import Path


DEFAULT_CONFIG = {
    "project": {"name": "firmware-project", "version": "0.1.0", "requirements": []},
    "target": {"board": "unknown-board", "mcu": "unknown-mcu"},
    "build": {
        "system": "cmake",
        "configuration": "debug",
        "artifacts": {
            "elf": "build/target/debug/firmware.elf",
            "hex": "build/target/debug/firmware.hex",
            "map": "build/target/debug/firmware.map",
        },
    },
    "flash": {"tool": "openocd", "verify": True, "reset_after_flash": True},
    "debug": {
        "server": "openocd",
        "client": "arm-none-eabi-gdb",
        "symbols": "build/target/debug/firmware.elf",
    },
    "monitoring": {
        "transport": "uart",
        "baud": 115200,
        "capture": "artifacts/runtime/serial.log",
        "required_events": ["boot.complete"],
    },
    "validation": {"tests": []},
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--init", metavar="PATH", help="Write a starter JSON config")
    parser.add_argument("--force", action="store_true", help="Allow --init to replace an existing file")
    parser.add_argument("--print-default", action="store_true", help="Print default JSON config")
    args = parser.parse_args()

    if args.print_default:
        print(json.dumps(DEFAULT_CONFIG, indent=2))
        return 0

    if args.init:
        path = Path(args.init).expanduser()
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and not args.force:
            raise SystemExit(f"refusing to overwrite existing config: {path}; rerun with --force")
        temporary_path: Path | None = None
        try:
            with tempfile.NamedTemporaryFile(
                mode="w", encoding="utf-8", dir=path.parent, prefix=f".{path.name}.", delete=False
            ) as temporary:
                temporary.write(json.dumps(DEFAULT_CONFIG, indent=2) + "\n")
                temporary_path = Path(temporary.name)
            os.replace(temporary_path, path)
        finally:
            if temporary_path is not None and temporary_path.exists():
                temporary_path.unlink()
        print(path)
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
