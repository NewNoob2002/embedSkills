---
name: flash-idf
description: Flash and verify ESP-IDF firmware with idf.py, esptool.py, serial bootloaders, and ESP32-family targets. Use when programming ESP-IDF build artifacts, selecting serial ports, monitoring boot output, or diagnosing ESP flashing failures.
---

# Flash IDF

Use this skill for ESP-IDF deployment.

## Applicable Scenarios

Use for ESP32-family serial bootloader flashing, `idf.py flash`, `esptool.py`, monitor startup, and ESP boot validation.

## Necessary Inputs

Require serial port, baud rate if nondefault, ESP-IDF build artifacts, target chip, reset mode if relevant, and monitor requirements.

## Automatic Detection

Look for ESP-IDF build directories, `flasher_args.json`, serial ports, `sdkconfig`, `idf.py` output, and bootloader/partition/app binaries.

For the ESP-IDF environment, first check whether `idf.py` is on `PATH` and `IDF_PATH` points to a directory containing `export.sh`. If either is missing, automatically search likely SDK locations for `esp-idf/export.sh`, prioritizing:

1. `$IDF_PATH/export.sh` when `IDF_PATH` is already set.
2. `$HOME/esp/esp-idf/export.sh` and `$HOME/esp-idf/export.sh`.
3. Any `esp-idf/export.sh` under `$HOME/.espressif`, including nested SDK layouts.
4. Other shallow `esp-idf/export.sh` matches under `$HOME/esp`.

When a candidate is found, export it into the active shell with `source <candidate>/export.sh` before running any `idf.py` command. Because shell environment changes do not persist across separate command invocations, source `export.sh` in the same shell session or same command that runs `idf.py`.

## Execution Steps

Confirm or bootstrap the IDF environment, select port, flash artifacts, verify tool output, reset target, optionally start monitor, and capture deployment plus boot evidence.

## Failure Offloading

Hand missing artifacts to `build-idf`, runtime logs to `serial-monitor`, memory/partition issues to `memory-analysis`, and full test orchestration to `workflow`.

## Platform Specifications

Serial ports are `COMx` on Windows and `/dev/tty*` on Unix-like systems. Boot mode may depend on USB bridge wiring, reset, and boot straps.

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
