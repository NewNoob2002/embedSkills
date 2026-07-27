---
name: flash-openocd
description: Flash and verify embedded firmware with OpenOCD using ST-Link, CMSIS-DAP, J-Link, or compatible probes. Use when programming ELF/HEX/BIN artifacts, selecting probe serials, resetting targets, capturing flash logs, or diagnosing OpenOCD deployment failures.
---

# Flash OpenOCD

Use this skill to program a target and verify the deployed image.

Read [routing notes](references/usage.md) when combining deployment with debug, monitoring, or HIL.

## Applicable Scenarios

Use when programming MCU firmware through OpenOCD with ST-Link, CMSIS-DAP, J-Link, or other supported probes.

## Necessary Inputs

Require firmware artifact path, OpenOCD interface config, target config, probe serial when needed, reset policy, and verification requirement.

For a raw `.bin`, also require the exact flash base address. Read `shared/safety.md` and create `safety_preflight` before any state-changing command.

## Automatic Detection

Look for `openocd.cfg`, `interface/*.cfg`, `target/*.cfg`, board config files, ST-Link/CMSIS-DAP hints, and build artifacts from `build-cmake`.

## Execution Steps

Select probe/configs, halt or reset target, program artifact, verify flash, reset or run target, and capture logs plus artifact checksum.

## Failure Offloading

Hand symbol or post-flash inspection issues to `debug-gdb-openocd`, boot-log failures to `serial-monitor`, hardware wiring or power evidence to `visa-debug`, and artifact-generation problems to `build-cmake`.

## Platform Specifications

OpenOCD config names and USB permissions vary by OS. On Windows, account for driver binding; on Linux, account for udev access.

## Output Conventions

Emit `deployment_result` from `shared/contracts.md`, including tool version when available, probe identity, target voltage, artifact checksum, verify result, reset behavior, and log path.

## Handover Relationships

Pass verified hardware to `debug-gdb-openocd`, `serial-monitor`, `can-debug`, `modbus-debug`, `visa-debug`, or `workflow`.

## Workflow

1. Consume the exact build artifact from the build output contract.
2. Select interface and target config files.
3. Include probe serial when more than one probe may be connected.
4. Halt/reset target into a known state.
5. Program and verify the image.
6. Reset or run the target according to the test plan.
7. Store flash logs and artifact checksum.

## Preferred Command

ELF and Intel HEX carry addresses:

```bash
openocd -f interface/<probe>.cfg -f target/<mcu>.cfg -c "program <firmware.elf|firmware.hex> verify reset exit"
```

A raw binary does not. Supply its verified base address explicitly:

```bash
openocd -f interface/<probe>.cfg -f target/<mcu>.cfg -c "program firmware.bin verify reset exit <flash-base-address>"
```

Confirm the exact syntax supported by the installed OpenOCD version before executing; never guess the address.

## Output Contract

Follow `shared/contracts.md#deployment-contract`.

## Failure Handling

Use `shared/failure-taxonomy.md` for probe-not-found, target-voltage, protection, verify, and reset failures. Do not keep retrying flash operations without checking cable, power, reset mode, and target config. Never mass-erase, unlock protection, or change option bytes unless explicitly in scope and recoverability is understood.
