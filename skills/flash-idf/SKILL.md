---
name: flash-idf
description: Flash and verify ESP-IDF firmware with idf.py, esptool.py, serial bootloaders, and ESP32-family targets. Use when programming ESP-IDF build artifacts, selecting serial ports, monitoring boot output, or diagnosing ESP flashing failures.
---

# Flash IDF

Use this skill for ESP-IDF deployment.

Read [routing notes](references/usage.md) when combining deployment with monitoring or HIL.

## Applicable Scenarios

Use for ESP32-family serial bootloader flashing, `idf.py flash`, `esptool.py`, monitor startup, and ESP boot validation.

## Necessary Inputs

Require serial port, baud rate if nondefault, ESP-IDF build artifacts, target chip, reset mode if relevant, and monitor requirements.

Read `shared/safety.md` and create `safety_preflight`. Preserve factory/NVS/calibration partitions unless the requested flash operation explicitly replaces them.

## Automatic Detection

Look for ESP-IDF build directories, `flasher_args.json`, serial ports, `sdkconfig`, `idf.py` output, and bootloader/partition/app binaries.

For the ESP-IDF environment, first check whether `idf.py` is on `PATH` and whether its reported version matches the project. On Unix-like hosts, validate `IDF_PATH/export.sh`; on Windows, inspect the initialized ESP-IDF shell and its matching PowerShell or command script. If Unix discovery is needed, search likely SDK locations for `esp-idf/export.sh`, prioritizing:

1. `$IDF_PATH/export.sh` when `IDF_PATH` is already set.
2. `$HOME/esp/esp-idf/export.sh` and `$HOME/esp-idf/export.sh`.
3. Any `esp-idf/export.sh` under `$HOME/.espressif`, including nested SDK layouts.
4. Other shallow `esp-idf/export.sh` matches under `$HOME/esp`.

When exactly one compatible Unix candidate is found, source `<candidate>/export.sh` in the same shell session that runs `idf.py`. On Windows, use Espressif's initialized PowerShell/Command Prompt environment or the matching export script; do not try to `source export.sh` in PowerShell. If multiple versions exist and the project does not identify one, report the candidates instead of selecting an arbitrary SDK.

## Execution Steps

Confirm or bootstrap the IDF environment, select port, flash artifacts, verify tool output, reset target, optionally start monitor, and capture deployment plus boot evidence.

## Failure Offloading

Hand missing artifacts to `build-idf`, runtime logs to `serial-monitor`, memory/partition issues to `memory-analysis`, and full test orchestration to `workflow`.

## Platform Specifications

Serial ports are `COMx` on Windows and `/dev/tty*` on Unix-like systems. Boot mode may depend on USB bridge wiring, reset, and boot straps.

Recommended Unix activation when `IDF_PATH` is already known and compatible:

```bash
[ -f "${IDF_PATH:?select the project-compatible ESP-IDF first}/export.sh" ]
. "$IDF_PATH/export.sh"
idf.py --version
```

Use `find` only to enumerate candidates. If it returns multiple ESP-IDF versions, select only the version requested by the project or user. Otherwise stop before build/flash and report the candidates.

## Output Conventions

Emit `deployment_result` and, when monitoring, `runtime_monitor` from `shared/contracts.md`.

## Handover Relationships

Pass programmed hardware to `serial-monitor`, protocol validation skills, or `workflow`.

## Workflow

1. Confirm or discover `IDF_PATH`, source `export.sh`, and verify `idf.py --version`.
2. Select serial port and baud rate.
3. Flash with `idf.py -p <port> flash`.
4. Capture output and reset behavior.
5. Start monitor when boot evidence is required.

## Preferred Commands

```bash
idf.py -p <port> flash
idf.py -p <port> monitor
```

## Output Contract

Follow `shared/contracts.md#deployment-contract` and `shared/contracts.md#runtime-monitor-contract`.
