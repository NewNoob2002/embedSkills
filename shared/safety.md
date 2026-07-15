# Embedded Hardware Safety

Apply these guardrails before commands that can change hardware, storage, buses, or lab equipment.

## Authorization Boundary

- Treat inspection, configuration discovery, log reading, and dry runs as read-only.
- Treat erase, flash, fuse/option-byte changes, protection changes, mass-storage writes, bus transmission, actuator commands, and instrument output enable as state-changing.
- Execute state-changing steps only when they are within the user's requested scope and the exact target is identified. Stop for clarification when the board, probe, storage device, address, voltage/current limit, or artifact is ambiguous.

## Preflight

1. Record the exact target, probe or adapter serial, power state, artifact path, checksum, and tool version.
2. Confirm the artifact matches the MCU/board and that raw binaries have an explicit load address or partition.
3. Preserve recoverability: back up device-specific calibration, MAC/keys, partition tables, and boot configuration when the workflow may overwrite them.
4. Check power, voltage levels, grounds, isolation, reset/boot straps, and emergency-stop expectations.
5. Use the least invasive operation first; capture passive evidence before transmitting or modifying state.

## Never Guess

- Never infer a raw `.bin` load address, Linux block device, partition number, fuse value, option byte, security key, or safe instrument limit.
- Never disable readout/security protection or erase unique provisioning data merely to make flashing succeed.
- Never use a force or mass-erase option until its effect and recovery path are explicit.

## Postflight

Verify the written data, restore the requested run/safe state, turn instrument outputs off when the test requires cleanup, and record the exact command plus result in the relevant contract.
