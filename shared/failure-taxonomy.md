# Embedded Failure Taxonomy

Use this taxonomy to classify failures consistently.

## Build

- `build.toolchain.missing`: compiler, linker, CMake, IDF, or vendor tool is unavailable.
- `build.config.invalid`: target, preset, SDK path, or generated config is wrong.
- `build.compile.error`: source compilation failed.
- `build.link.undefined`: unresolved symbol or missing library.
- `build.link.memory-overflow`: flash, RAM, heap, stack, or section exceeds memory.
- `build.artifact.missing`: expected ELF, HEX, BIN, map, metadata, or size file was not produced.

## Flash

- `flash.probe.not-found`: debug probe not detected or wrong serial selected.
- `flash.target.power`: target voltage, power, reset, or boot mode issue.
- `flash.target.config`: wrong OpenOCD, J-Link, IDF, or target device configuration.
- `flash.protect.locked`: readout or write protection blocks programming.
- `flash.verify.failed`: programmed memory does not match artifact.
- `flash.reset.failed`: reset or run command failed after programming.

## Debug

- `debug.server.failed`: debug server failed to start or bind port.
- `debug.connect.failed`: GDB or client cannot connect.
- `debug.symbol.mismatch`: ELF/AXF symbols do not match programmed image.
- `debug.halt.failed`: target cannot halt or reset deterministically.
- `debug.fault`: hard fault, bus fault, memory fault, usage fault, assert, or panic.

## Runtime Monitor

- `monitor.port.busy`: serial or trace port is unavailable.
- `monitor.settings.invalid`: baud, channel, or transport settings are wrong.
- `monitor.no-output`: target produced no logs.
- `monitor.event.missing`: required boot or health event not observed.
- `monitor.format.invalid`: structured logs cannot be parsed.

## Protocol and Bus

- `bus.adapter.not-found`: CAN, Modbus, VISA, or custom adapter unavailable.
- `bus.settings.invalid`: bitrate, serial settings, unit ID, resource, or timing wrong.
- `bus.timeout`: expected response not received.
- `bus.payload.invalid`: frame, register value, SCPI response, or decoded signal mismatch.
- `bus.timing.invalid`: cycle time, latency, or ordering outside tolerance.
- `bus.electrical`: termination, wiring, voltage, or physical layer issue.

## Test and CI

- `test.unit.failed`: host-side unit test failed.
- `test.hil.failed`: hardware-in-the-loop test failed.
- `test.coverage.low`: coverage below threshold.
- `ci.resource.unavailable`: required board, probe, instrument, or bus resource unavailable.
- `ci.artifact.missing`: evidence or release artifact missing.
