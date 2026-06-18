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

## Execution Steps

Select port, flash artifacts, verify tool output, reset target, optionally start monitor, and capture deployment plus boot evidence.

## Failure Offloading

Hand missing artifacts to `build-idf`, runtime logs to `serial-monitor`, memory/partition issues to `memory-analysis`, and full test orchestration to `workflow`.

## Platform Specifications

Serial ports are `COMx` on Windows and `/dev/tty*` on Unix-like systems. Boot mode may depend on USB bridge wiring, reset, and boot straps.

## Output Conventions

Emit `deployment_result` and, when monitoring, `runtime_monitor` from `shared/contracts.md`.

## Handover Relationships

Pass programmed hardware to `serial-monitor`, protocol validation skills, or `workflow`.

## Workflow

1. Consume artifacts from `idf.py build`.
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
