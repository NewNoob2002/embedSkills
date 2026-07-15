---
name: build-idf
description: Build ESP-IDF firmware projects with idf.py, CMake, partition tables, sdkconfig, and Espressif toolchains. Use when configuring ESP32 builds, generating app binaries, checking size, or diagnosing ESP-IDF compile and link failures.
---

# Build IDF

Use this skill for ESP-IDF build workflows.

Read [routing notes](references/usage.md) when combining this build with downstream skills.

## Applicable Scenarios

Use for ESP-IDF projects targeting ESP32-family chips with `idf.py`, ESP-IDF CMake, partition tables, and `sdkconfig`.

## Necessary Inputs

Require project root, target chip, ESP-IDF version or environment, `sdkconfig`, partition table, build profile, and expected app target.

## Automatic Detection

Look for `sdkconfig`, `main/CMakeLists.txt`, `idf_component.yml`, `partitions.csv`, `managed_components`, and `build/project_description.json`.

For the ESP-IDF environment, first check whether `idf.py` is on `PATH` and whether its reported version matches the project. On Unix-like hosts, validate `IDF_PATH/export.sh`; on Windows, inspect the initialized ESP-IDF shell and its matching PowerShell or command script. If Unix discovery is needed, search likely SDK locations for `esp-idf/export.sh`, prioritizing:

1. `$IDF_PATH/export.sh` when `IDF_PATH` is already set.
2. `$HOME/esp/esp-idf/export.sh` and `$HOME/esp-idf/export.sh`.
3. Any `esp-idf/export.sh` under `$HOME/.espressif`, including nested SDK layouts.
4. Other shallow `esp-idf/export.sh` matches under `$HOME/esp`.

When exactly one compatible Unix candidate is found, source `<candidate>/export.sh` in the same shell session that runs `idf.py`. On Windows, use Espressif's initialized PowerShell/Command Prompt environment or the matching export script; do not try to `source export.sh` in PowerShell. If multiple versions exist and the project does not identify one, report the candidates instead of selecting an arbitrary SDK.

## Execution Steps

Confirm or bootstrap the IDF environment, set target if needed, build with `idf.py build`, inspect size output, and preserve app, bootloader, partition table, ELF, map, and flash args.

## Failure Offloading

Hand flashing to `flash-idf`, serial boot evidence to `serial-monitor`, map/partition pressure to `memory-analysis`, and analyzer findings to `static-analysis`.

## Platform Specifications

ESP-IDF environment activation differs by OS and shell. On Unix-like shells, prefer sourcing the discovered `export.sh`; on Windows, use the matching ESP-IDF command prompt or export script. Keep `sdkconfig` and partition table changes explicit and versioned.

Recommended Unix activation when `IDF_PATH` is already known and compatible:

```bash
[ -f "${IDF_PATH:?select the project-compatible ESP-IDF first}/export.sh" ]
. "$IDF_PATH/export.sh"
idf.py --version
```

Use `find` only to enumerate candidates. If it returns multiple ESP-IDF versions, select only the version requested by the project or user. Otherwise stop before configuration changes and report the candidates.

## Output Conventions

Emit `build_output` from `shared/contracts.md`, adapted for ESP-IDF app, bootloader, partition table, ELF, map, size, and flash argument artifacts.

## Handover Relationships

Pass build artifacts to `flash-idf`, `serial-monitor`, `memory-analysis`, `static-analysis`, or `workflow`.

## Workflow

1. Confirm or discover `IDF_PATH`, source `export.sh`, and verify `idf.py --version`.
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
