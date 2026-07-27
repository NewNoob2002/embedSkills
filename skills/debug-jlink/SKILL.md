---
name: debug-jlink
description: Debug embedded firmware with SEGGER J-Link GDB Server, J-Link RTT, and GDB. Use for breakpoints, stepping, memory/register inspection, RTT log capture, fault diagnosis, or J-Link-specific target debug sessions.
---

# Debug J-Link

Use this skill for SEGGER-backed debug sessions.

Read [routing notes](references/usage.md) when correlating flash, RTT, memory, RTOS, and log evidence.

## Applicable Scenarios

Use for J-Link GDB Server sessions, SEGGER RTT workflows, target faults, breakpoint sessions, and register/memory inspection.

## Necessary Inputs

Require exact ELF/AXF symbols, device name, interface, speed, probe serial when needed, GDB server port, and debug objective. Read `shared/safety.md` and create `safety_preflight` before a reset, halt, run, or timing-perturbing debug attachment.

## Automatic Detection

Look for J-Link scripts, RTT logging, SEGGER configs, ELF artifacts, prior `flash-jlink` evidence, and RTOS debug plugin availability.

## Execution Steps

Start J-Link GDB Server, connect GDB with exact symbols, reset/halt, inspect or run, capture transcript/registers/backtrace, and collect RTT logs when required.

## Failure Offloading

Hand deployment issues to `flash-jlink`, memory/map analysis to `memory-analysis`, scheduler state to `rtos-debug`, and runtime log normalization to `serial-monitor`.

## Platform Specifications

Default GDB Server port is often `2331`. Device names, reset strategies, RTT channels, and J-Link installation paths vary across hosts.

## Output Conventions

Emit `debug_session` and optionally `runtime_monitor` from `shared/contracts.md`.

## Handover Relationships

Pass debug evidence to `memory-analysis`, `rtos-debug`, `serial-monitor`, or `workflow`.

## Workflow

1. Record approved reset/halt impact, board/probe identity, and recovery plan in `safety_preflight` when target state can change.
2. Start J-Link GDB Server with device, interface, speed, and serial.
2. Launch GDB with the exact ELF artifact.
3. Connect to the configured GDB port, commonly `localhost:2331`.
4. Reset and halt only when approved by the preflight; otherwise begin with passive inspection.
5. Capture registers, backtrace, and fault registers on failure.
6. Use RTT capture when runtime logs are required.

## Output Contract

Follow `shared/contracts.md#debug-session-contract` and `shared/contracts.md#runtime-monitor-contract`.
