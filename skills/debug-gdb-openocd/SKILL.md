---
name: debug-gdb-openocd
description: Debug embedded firmware with GDB connected to OpenOCD. Use for scripted debug sessions, breakpoints, stepping, register and memory inspection, fault backtraces, core register capture, or reproducing target failures with exact ELF symbols.
---

# Debug GDB OpenOCD

Use this skill to connect GDB to a target through OpenOCD.

Read [routing notes](references/usage.md) when correlating flash, fault, memory, RTOS, and log evidence.

## Applicable Scenarios

Use for OpenOCD-backed GDB debugging, crash reproduction, breakpoint sessions, register inspection, memory reads, and fault capture.

## Necessary Inputs

Require exact ELF/AXF symbols, OpenOCD server config or active port, target state, expected reset mode, and debug objective. Read `shared/safety.md` and create `safety_preflight` before attaching if reset, halt, run, or breakpoint handling can change target timing or state.

## Automatic Detection

Look for `debug/*.gdb`, `openocd.cfg`, ELF files with symbols, Cortex-M startup files, fault handlers, and prior `deployment_result` evidence.

## Execution Steps

Start or connect to OpenOCD, launch GDB with exact symbols, reset/halt, set breakpoints or inspect fault state, capture transcript, registers, backtrace, and memory dumps.

## Failure Offloading

Hand map/address interpretation to `memory-analysis`, RTOS task state to `rtos-debug`, OpenOCD connection problems to `flash-openocd`, and runtime-event correlation to `serial-monitor`.

## Platform Specifications

Use `arm-none-eabi-gdb` or compatible target GDB. OpenOCD default GDB port is commonly `3333`, but project configs may override it.

## Output Conventions

Emit `debug_session` from `shared/contracts.md`, preserving exact symbol path, transcript, register dump, backtrace, and memory dumps.

## Handover Relationships

Pass fault evidence to `memory-analysis`, scheduler evidence to `rtos-debug`, and validated target state back to `workflow`.

## Workflow

1. Record approved reset/halt impact, board/probe identity, and recovery plan in `safety_preflight` when target state can change.
2. Start OpenOCD with the same probe and target used for flashing.
2. Launch GDB with the exact ELF artifact from the build.
3. Connect to `localhost:3333`.
4. Reset and halt only when approved by the preflight; otherwise begin with passive inspection.
5. Load symbols only from the matching ELF.
6. Capture registers, backtrace, fault status registers, and relevant memory on failure.

## GDB Skeleton

```gdb
target extended-remote localhost:3333
monitor reset halt
info registers
break main
continue
```

## Output Contract

Follow `shared/contracts.md#debug-session-contract`.

## Fault Triage

For Cortex-M faults, inspect the fault registers implemented by the exact core (for example CFSR, HFSR, MMFAR, and BFAR on cores that provide them), plus MSP, PSP, LR, PC, and xPSR. Decode the exception stack frame and EXC_RETURN before trusting a raw backtrace. Preserve the GDB transcript as debug evidence.
