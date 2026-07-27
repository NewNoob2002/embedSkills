#!/usr/bin/env python3
"""Detect likely embedded project type and useful entry points."""

from __future__ import annotations

import json
from pathlib import Path


MARKERS = {
    "cmake": ["CMakeLists.txt", "CMakePresets.json"],
    "esp-idf": ["sdkconfig", "main/CMakeLists.txt"],
    "platformio": ["platformio.ini"],
    "make": ["Makefile", "makefile"],
    "meson": ["meson.build", "meson_options.txt"],
    "keil": ["*.uvprojx", "*.uvoptx"],
    "iar": ["*.eww", "*.ewp"],
    "stm32": ["*.ioc", "Drivers/STM32*_HAL_Driver"],
    "zephyr": ["west.yml", "prj.conf"],
    "buildroot": ["Config.in", "package/Config.in", "configs/*_defconfig", "external.desc"],
    "yocto": [
        "conf/bblayers.conf",
        "build/conf/bblayers.conf",
        "meta-*/conf/layer.conf",
        "oe-init-build-env",
        "poky/oe-init-build-env",
        "*.bb",
        "*.bbappend",
    ],
    "embedded-linux": [
        "fitImage",
        "uImage",
        "Image",
        "zImage",
        "*.dtb",
        "rootfs.*",
        "arch/*/boot/dts",
    ],
}


def glob_exists(root: Path, pattern: str) -> bool:
    return any(root.glob(pattern))


def detect(root: Path) -> dict:
    hits: dict[str, list[str]] = {}
    for kind, patterns in MARKERS.items():
        found = []
        for pattern in patterns:
            if any(ch in pattern for ch in "*?[]"):
                if glob_exists(root, pattern):
                    found.append(pattern)
            elif (root / pattern).exists():
                found.append(pattern)
        if found:
            hits[kind] = found

    suggestions = []
    manual_selection = []
    if "esp-idf" in hits:
        suggestions.extend(["build-idf", "flash-idf", "serial-monitor"])
    elif "cmake" in hits:
        suggestions.append("build-cmake")
    if "stm32" in hits:
        suggestions.append("stm32-hal-development")
    if "platformio" in hits:
        suggestions.extend(["workflow", "serial-monitor", "static-analysis"])
    if "zephyr" in hits:
        suggestions.extend(["build-cmake", "rtos-debug", "serial-monitor"])
    if {"buildroot", "yocto", "embedded-linux"} & hits.keys():
        suggestions.extend([
            "embedded-linux-development",
            "deploy-embedded-linux",
            "debug-embedded-linux",
        ])
    if {"make", "meson"} & hits.keys():
        suggestions.extend(["workflow", "code-review-c-cpp", "static-analysis"])
    for tool in ("platformio", "keil", "iar"):
        if tool in hits:
            manual_selection.append(
                f"{tool} project detected: no dedicated build/flash skill is bundled; use workflow only after selecting the project-owned toolchain."
            )

    classification = "unknown"
    for candidate in ("esp-idf", "zephyr", "stm32", "yocto", "buildroot", "embedded-linux", "cmake"):
        if candidate in hits:
            classification = candidate
            break

    return {
        "root": str(root.resolve()),
        "classification": classification,
        "markers": hits,
        "suggested_skills": sorted(set(suggestions)),
        "manual_selection_required": manual_selection,
    }


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".", help="Project root")
    args = parser.parse_args()

    print(json.dumps(detect(Path(args.path)), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
