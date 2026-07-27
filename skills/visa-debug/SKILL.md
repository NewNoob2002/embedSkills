---
name: visa-debug
description: Control and validate lab instruments with VISA or SCPI during embedded hardware verification. Use when automating power supplies, oscilloscopes, DMMs, signal generators, electronic loads, SCPI commands, or instrument-backed HIL tests.
---

# VISA Debug

Use this skill to integrate lab instruments into firmware validation.

Read [routing notes](references/usage.md) when coordinating instruments with firmware, protocol, or HIL work.

## Applicable Scenarios

Use for SCPI/VISA-controlled power supplies, oscilloscopes, DMMs, signal generators, electronic loads, and instrument-backed HIL tests.

## Necessary Inputs

Require VISA resource name, backend, safe limits, SCPI sequence, measurement tolerances, timeout, and cleanup state.

Read `shared/safety.md` and create `safety_preflight` before output enable, load changes, waveform generation, or limit changes.

## Automatic Detection

Look for PyVISA scripts, SCPI command files, instrument resource strings, HIL test configs, and power/measurement requirements.

## Execution Steps

Identify instruments, query identity, apply safe limits, execute SCPI sequence, collect measurements, compare tolerances, restore safe state, and store command/response evidence.

## Failure Offloading

Hand firmware log correlation to `serial-monitor`, protocol stimulus to `can-debug` or `modbus-debug`, driver-level analog/timing defects to `peripheral-driver`, and orchestration to `workflow`.

## Platform Specifications

VISA backends differ by installation: NI-VISA, Keysight VISA, pyvisa-py, USBTMC, TCPIP, GPIB, and serial resources require different drivers and permissions.

## Output Conventions

Emit measurement evidence using `bus_validation` or release evidence contracts, including instrument ID, commands, responses, units, tolerances, and pass/fail.

## Handover Relationships

Pass measured hardware evidence to `workflow`, stimulus context to protocol skills, and firmware correlations to `serial-monitor`.

## Workflow

1. Identify instrument resource names and required backend.
2. Query `*IDN?` and store instrument identity.
3. Apply safe limits before enabling outputs.
4. Run SCPI command sequences for the test.
5. Read measurements and compare against tolerances.
6. Return instruments to a safe state.
7. Store commands, responses, measurements, and pass/fail.

## Safety

Require explicit voltage, current, power, frequency, duty-cycle, load, and timeout limits as applicable. Query current state when safe, configure limits before setpoints, enable output last, and use `try/finally`-style cleanup in automation. Never assume an output is safe to enable.

## Output Contract

Follow `shared/contracts.md#bus-and-instrument-validation-contract`.
