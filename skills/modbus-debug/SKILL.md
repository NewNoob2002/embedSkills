---
name: modbus-debug
description: Debug and validate Modbus RTU or Modbus TCP communication for embedded devices. Use when testing slave IDs, function codes, register maps, timing, CRC, exception responses, serial settings, or Modbus CI/HIL evidence.
---

# Modbus Debug

Use this skill to validate Modbus protocol behavior against requirements.

Read [routing notes](references/usage.md) when coordinating protocol, firmware, instrument, or HIL evidence.

## Applicable Scenarios

Use for Modbus RTU/TCP register validation, slave behavior, master behavior, CRC failures, exception responses, timing, and HIL protocol gates.

## Necessary Inputs

Require RTU/TCP mode, port or host, baud/parity/stop bits for RTU, unit ID, register map, function codes, expected values, and timing limits.

Read `shared/safety.md` and create `safety_preflight` before writes. Resolve whether documentation uses zero-based protocol offsets or one-based `4xxxx/3xxxx` notation. Treat all write functions as state-changing and do not issue them without explicit expected values and a cleanup plan.

## Automatic Detection

Look for Modbus libraries, register-map files, RS-485/UART settings, TCP port `502`, HIL scripts, and requirement IDs tied to registers.

## Execution Steps

Open bus connection, execute read/write requests, capture request/response/timing, validate values and exception codes, and report pass/fail per register or scenario.

## Failure Offloading

Hand UART/RS-485 driver issues to `peripheral-driver`, runtime state mismatches to `serial-monitor`, instrument stimulus to `visa-debug`, and orchestration to `workflow`.

## Platform Specifications

RTU depends on serial adapter timing and line direction control. TCP depends on network reachability and unit ID routing.

## Output Conventions

Emit `bus_validation` from `shared/contracts.md` with adapter settings, request/response records, timing, raw capture, decoded report, and requirement mapping.

## Handover Relationships

Pass protocol evidence to `workflow`, driver defects to `peripheral-driver`, and correlated logs to `serial-monitor`.

## Workflow

1. Identify RTU or TCP mode.
2. Confirm port, baud, parity, stop bits, slave ID, and timeout for RTU.
3. Confirm host, port, unit ID, and timeout for TCP.
4. Load the register map and resolve address notation; do not infer ambiguous offsets.
5. Execute passive reads first, then only authorized writes for each required register.
6. Capture request, response, timing, and exception codes.
7. Compare results with acceptance criteria.

## Evidence

Record function code, address, quantity, payload, response, elapsed time, and pass/fail. Include CRC errors and exception responses directly in the report.

## Output Contract

Follow `shared/contracts.md#bus-and-instrument-validation-contract`.
