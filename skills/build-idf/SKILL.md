---
name: build-idf
description: Build ESP-IDF firmware projects with idf.py, CMake, partition tables, sdkconfig, and Espressif toolchains. Use when configuring ESP32 builds, generating app binaries, checking size, or diagnosing ESP-IDF compile and link failures.
---

# Build IDF

Use this skill for ESP-IDF build workflows.

## Applicable Scenarios

Use for ESP-IDF projects targeting ESP32-family chips with `idf.py`, ESP-IDF CMake, partition tables, and `sdkconfig`.

## Necessary Inputs

Require project root, target chip, ESP-IDF version or environment, `sdkconfig`, partition table, build profile, and expected app target.

## Automatic Detection

Look for `sdkconfig`, `main/CMakeLists.txt`, `idf_component.yml`, `partitions.csv`, `managed_components`, and `build/project_description.json`.

## Execution Steps

Confirm IDF environment, set target if needed, build with `idf.py build`, inspect size output, and preserve app, bootloader, partition table, ELF, map, and flash args.

## Failure Offloading

Hand flashing to `flash-idf`, serial boot evidence to `serial-monitor`, map/partition pressure to `memory-analysis`, and analyzer findings to `static-analysis`.

## Platform Specifications

ESP-IDF environment activation differs by OS and shell. Keep `sdkconfig` and partition table changes explicit and versioned.

## Output Conventions

Emit `build_output` from `shared/contracts.md`, adapted for ESP-IDF app, bootloader, partition table, ELF, map, size, and flash argument artifacts.

## Handover Relationships

Pass build artifacts to `flash-idf`, `serial-monitor`, `memory-analysis`, `static-analysis`, or `workflow`.

## Workflow

1. Confirm `IDF_PATH`, target chip, `sdkconfig`, and ESP-IDF version.
2. Run target selection when needed.
3. Build with `idf.py build`.
4. Preserve app, bootloader, partition table, ELF, map, and size output.
5. Store build metadata and source revision.

## Preferred Commands

```bash
idf.py set-target <esp32|esp32s3|esp32c3>
idf.py build
idf.py size
```

## Output Contract

Follow `shared/contracts.md#build-output-contract`.
