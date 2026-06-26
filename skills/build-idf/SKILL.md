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

For the ESP-IDF environment, first check whether `idf.py` is on `PATH` and `IDF_PATH` points to a directory containing `export.sh`. If either is missing, automatically search likely SDK locations for `esp-idf/export.sh`, prioritizing:

1. `$IDF_PATH/export.sh` when `IDF_PATH` is already set.
2. `$HOME/esp/esp-idf/export.sh` and `$HOME/esp-idf/export.sh`.
3. Any `esp-idf/export.sh` under `$HOME/.espressif`, including nested SDK layouts.
4. Other shallow `esp-idf/export.sh` matches under `$HOME/esp`.

When a candidate is found, export it into the active shell with `source <candidate>/export.sh` before running any `idf.py` command. Because shell environment changes do not persist across separate command invocations, source `export.sh` in the same shell session or same command that runs `idf.py`.

## Execution Steps

Confirm or bootstrap the IDF environment, set target if needed, build with `idf.py build`, inspect size output, and preserve app, bootloader, partition table, ELF, map, and flash args.

## Failure Offloading

Hand flashing to `flash-idf`, serial boot evidence to `serial-monitor`, map/partition pressure to `memory-analysis`, and analyzer findings to `static-analysis`.

## Platform Specifications

ESP-IDF environment activation differs by OS and shell. On Unix-like shells, prefer sourcing the discovered `export.sh`; on Windows, use the matching ESP-IDF command prompt or export script. Keep `sdkconfig` and partition table changes explicit and versioned.

Recommended Unix bootstrap:

```bash
if ! command -v idf.py >/dev/null 2>&1 || [ ! -f "${IDF_PATH:-}/export.sh" ]; then
  export IDF_PATH="$(
    find "$HOME/esp" "$HOME/.espressif" -maxdepth 6 -type f -path '*/esp-idf/export.sh' 2>/dev/null \
      | sed 's#/export.sh$##' \
      | head -n 1
  )"
  [ -n "$IDF_PATH" ] && . "$IDF_PATH/export.sh"
fi
idf.py --version
```

If `find` returns multiple ESP-IDF versions, prefer the version requested by the project or user; otherwise use the first valid `export.sh` and report the selected `IDF_PATH`.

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
