---
name: flash-jlink
description: Flash and verify embedded firmware with SEGGER J-Link tools. Use when programming ELF/HEX/BIN artifacts via JLinkExe, J-Flash, J-Link Commander, J-Link RTT workflows, probe serial selection, or diagnosing SEGGER flashing failures.
---

# Flash J-Link

Use this skill for SEGGER J-Link deployment.

Read [routing notes](references/usage.md) when combining deployment with debug, monitoring, or HIL.

## Applicable Scenarios

Use when firmware must be programmed with SEGGER J-Link Commander, J-Flash, or related J-Link tooling.

## Necessary Inputs

Require device name, probe serial when needed, interface, speed, firmware artifact, verify policy, and reset/run policy.

For a raw `.bin`, also require the exact load address. Read `shared/safety.md` and create `safety_preflight` before any state-changing command.

## Automatic Detection

Look for `.jlink` scripts, SEGGER project files, RTT usage, J-Link probe notes, device names, and artifacts from `build-cmake`.

## Execution Steps

Prepare command script, connect to target, load artifact, verify, reset or run, and capture SEGGER logs plus checksum.

## Failure Offloading

Hand post-flash debugging to `debug-jlink`, boot logs to `serial-monitor`, artifact issues to `build-cmake`, and hardware measurement issues to `visa-debug`.

## Platform Specifications

J-Link device names must match SEGGER naming. SWD/JTAG speed, reset strategy, and license/tool availability can be platform-specific.

## Output Conventions

Emit `deployment_result` from `shared/contracts.md`, including SEGGER tool, probe serial, device, interface, speed, artifact checksum, verify status, and log path.

## Handover Relationships

Pass verified hardware to `debug-jlink`, `serial-monitor`, bus validation skills, or `workflow`.

## Workflow

1. Confirm device name, interface, speed, and probe serial.
2. Generate or use an existing J-Link command script.
3. Program the artifact.
4. Verify flash.
5. Reset or run target.
6. Store J-Link logs and artifact checksum.

## Command Script Example

Use a checksummed binary and its verified address when an independent verification record is required:

```text
device <device-name>
si SWD
speed 4000
connect
loadfile <firmware.bin> <verified-address>
verifybin <firmware.bin> <verified-address>
r
g
exit
```

`verifybin <file> <address>` reads target memory and compares it with the binary; it requires any external-flash controller initialization needed for reading. For HEX/ELF, use the installed J-Link version's documented matching verification mechanism or a checksummed binary; treat a missing/failed verification result as `verified: false`. Never infer a binary address. Do not unlock, recover, or mass-erase a protected target unless that destructive operation is explicitly in scope.

## Output Contract

Follow `shared/contracts.md#deployment-contract`.
