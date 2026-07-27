---
name: can-debug
description: Debug and validate CAN or CAN-FD communication for embedded devices. Use when testing arbitration IDs, DLC, payloads, periodic frames, bitrate, filters, bus errors, DBC-driven checks, or CAN HIL evidence.
---

# CAN Debug

Use this skill to validate CAN bus behavior.

Read [routing notes](references/usage.md) when coordinating CAN evidence with firmware or HIL work.

## Applicable Scenarios

Use for CAN/CAN-FD frame validation, heartbeat checks, DBC signal checks, error-counter triage, timing, filters, and bus integration tests.

## Necessary Inputs

Require adapter/channel, bitrate, CAN-FD settings if any, expected arbitration IDs, DLC, payload or DBC signals, timing limits, and stimulus plan.

Read `shared/safety.md` and create `safety_preflight` before active traffic. Start listen-only when possible; transmit only when the requested scope and allowed arbitration IDs/payloads are explicit because CAN traffic may actuate hardware.

## Automatic Detection

Look for DBC files, CAN driver modules, SocketCAN or vendor adapter configs, expected frame IDs, HIL scripts, and bus requirement IDs.

## Execution Steps

Configure interface, capture baseline traffic, send or trigger frames, validate IDs/DLC/payload/timing/error state, and store raw plus decoded evidence.

## Failure Offloading

Hand CAN peripheral setup to `peripheral-driver`, firmware state correlation to `serial-monitor`, memory-related crashes to `memory-analysis`, and HIL sequencing to `workflow`.

## Platform Specifications

SocketCAN is common on Linux; Windows often uses vendor APIs. CAN-FD requires matching adapter, transceiver, bitrate, and data-phase settings.

## Output Conventions

Emit `bus_validation` from `shared/contracts.md` with interface settings, frames, decoded signals when available, timing checks, raw capture, report path, and pass/fail.

## Handover Relationships

Pass bus evidence to `workflow`, driver defects to `peripheral-driver`, and runtime correlations to `serial-monitor`.

## Workflow

1. Identify adapter, channel, bitrate, sample point, and CAN-FD settings.
2. Verify wiring, common ground, termination, transceiver mode, and bitrate; bring the interface up listen-only when possible.
3. Capture baseline traffic before stimulus.
4. Send only authorized frames or trigger firmware behavior.
5. Validate IDs, DLC, payload, timing, cycle time, and error counters.
6. Store raw trace and normalized report.

## Evidence

Record timestamp, interface, arbitration ID, direction, flags, DLC, payload, decoded signal values where available, and pass/fail.

## Output Contract

Follow `shared/contracts.md#bus-and-instrument-validation-contract`.
