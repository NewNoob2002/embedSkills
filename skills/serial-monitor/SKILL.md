---
name: serial-monitor
description: Capture and analyze embedded runtime logs over UART, serial ports, RTT, SWO, ITM, or simple telemetry streams. Use when validating boot logs, health events, structured firmware logs, baud settings, timestamps, or runtime evidence for CI/HIL.
---

# Serial Monitor

Use this skill to collect runtime evidence without an interactive debugger.

Read [routing notes](references/usage.md) when coordinating reset, trace, protocol, or HIL capture.

## Applicable Scenarios

Use for UART, RTT, SWO, ITM, boot logs, health events, smoke tests, and CI/HIL runtime telemetry capture.

## Necessary Inputs

Require transport, port/channel, baud or trace settings, capture duration, reset timing, required events, and output path.

Read `shared/safety.md` and create `safety_preflight` before toggling DTR/RTS, resetting/running the target, or changing trace controls.

## Automatic Detection

Look for serial-port names, RTT references, logging modules, required event lists, `idf.py monitor`, J-Link RTT usage, or HIL scripts.

## Execution Steps

Open capture before reset when boot matters, apply transport settings, collect raw logs, normalize events, check required events, and preserve raw plus structured evidence.

## Failure Offloading

Hand flash/reset problems to the relevant flash skill, RTT/J-Link issues to `debug-jlink`, missing protocol-triggered events to `can-debug` or `modbus-debug`, and instrument-triggered cases to `visa-debug`.

## Platform Specifications

Serial device names differ by OS: `COMx` on Windows and `/dev/tty*` on Unix-like systems. RTT/SWO/ITM require probe and target support.

## Output Conventions

Emit `runtime_monitor` from `shared/contracts.md` with raw capture, normalized JSONL if possible, settings, required-event summary, and pass/fail status.

## Handover Relationships

Pass runtime evidence to `workflow`, bus skills, `rtos-debug`, or debug skills for correlation.

## Workflow

1. Determine transport: UART, RTT, SWO, ITM, or project-specific stream.
2. Configure port, baud, parity, stop bits, and timeout.
3. Determine whether opening the port or toggling DTR/RTS resets or enters the bootloader; set lines only when approved by the preflight.
4. Start capture before reset when boot logs matter.
5. Reset or run the target only when it is in the approved scope.
6. Capture raw bytes losslessly before decoding text; record encoding and dropped/invalid byte counts.
7. Normalize important events and check required events from the test plan.

## Evidence

Store:

- Raw capture.
- Normalized JSONL events when possible.
- Start and stop timestamps.
- Port and transport settings.
- Required-event pass/fail summary.

## Output Contract

Follow `shared/contracts.md#runtime-monitor-contract`.
