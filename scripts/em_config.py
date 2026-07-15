#!/usr/bin/env python3
"""Create or inspect a closed-loop embedded workflow configuration."""

from __future__ import annotations

import argparse
import json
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
    parser.add_argument("--print-default", action="store_true", help="Print default JSON config")
    args = parser.parse_args()

    if args.print_default:
        print(json.dumps(DEFAULT_CONFIG, indent=2))
        return 0

    if args.init:
        path = Path(args.init)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(DEFAULT_CONFIG, indent=2) + "\n", encoding="utf-8")
        print(path)
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
