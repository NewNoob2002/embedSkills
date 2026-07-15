---
name: build-cmake
description: Build embedded firmware projects configured by CMake with Ninja, Makefile, or other CMake generators and cross-toolchains. Use when configuring, compiling, linking, generating ELF/HEX/BIN/map artifacts, producing compile_commands.json, checking size reports, or diagnosing CMake build failures for MCU firmware; do not use for unrelated hand-written Make or PlatformIO builds.
---

# Build CMake

Use this skill to produce reproducible embedded firmware build artifacts.

Read [routing notes](references/usage.md) when combining this build with downstream skills.

## Applicable Scenarios

Use for CMake projects using Ninja, Makefile, vendor, or other generators that must emit firmware artifacts.

## Necessary Inputs

Require project root, target or preset, build type, toolchain file if any, firmware target name, and expected artifact directory.

## Automatic Detection

Look for `CMakeLists.txt`, `CMakePresets.json`, toolchain files, linker scripts, `compile_commands.json`, and MCU-specific build directories. Use `shared/project_detect.py` when the project type is unclear.

## Execution Steps

Configure out-of-tree, build the firmware target, inspect compiler/linker output, run size reporting, and verify expected ELF/HEX/BIN/map/metadata artifacts.

## Failure Offloading

Hand memory overflow or section placement failures to `memory-analysis`, analyzer warnings to `static-analysis`, STM32 generated-code issues to `stm32-hal-development`, and deployment questions to `flash-openocd` or `flash-jlink`.

## Platform Specifications

Support Windows, Linux, and macOS shells where CMake and the cross-toolchain are available. Prefer existing presets and project toolchain files over invented flags.

## Output Conventions

Emit `build_output` from `shared/contracts.md` with source revision, compiler version, linker script, size report, map file, firmware images, and checksums when available.

## Handover Relationships

Pass successful artifacts to `flash-openocd`, `flash-jlink`, `debug-gdb-openocd`, `debug-jlink`, `memory-analysis`, or `static-analysis`.

## Workflow

1. Detect the project layout with `shared/project_detect.py` when target files are unclear.
2. Identify toolchain file, target board, MCU, build preset, and build type.
3. Configure out-of-tree under `build/<target>/<config>`.
4. Build the firmware target.
5. Confirm artifacts: ELF or AXF, HEX or BIN, map file, size report, metadata, and compile commands when supported.
6. Preserve the exact compiler, linker script, flags, source revision, and artifact checksums.
7. Run tests requested by the project and hand their evidence to `test-embedded-firmware`.

## Preferred Commands

```bash
cmake -S . -B build/<target>/<config> -DCMAKE_BUILD_TYPE=<Debug|Release> -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
cmake --build build/<target>/<config> --target <firmware-target>
ctest --test-dir build/<target>/<config> --output-on-failure
arm-none-eabi-size build/<target>/<config>/<firmware>.elf
```

## Output Contract

Follow `shared/contracts.md#build-output-contract`. If the project lacks metadata generation, create a small `build-metadata.json` next to the firmware artifacts.

## Failure Handling

Classify failures with `shared/failure-taxonomy.md`:

- Toolchain missing or wrong version.
- Linker script mismatch.
- Undefined symbols or section overflow.
- Generated source not included in target.
- Vendor SDK path not configured.
