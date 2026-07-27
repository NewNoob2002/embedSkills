# Embedded Hardware Safety

Read this file and create `safety_preflight` from `shared/contracts.md` before a command that can change target, storage, bus, or instrument state.

## State-Changing Operations

Treat erase, flash, fuse/option-byte/protection changes, storage writes, bus writes, actuator commands, instrument output changes, reset/halt/run, debugger attachment that can pause a target, and DTR/RTS toggling as state-changing. Inspection, passive capture, configuration discovery, and dry runs are read-only only when they do not alter these controls.

## Authorization Boundary

- Execute a state-changing operation only when it is within the user's requested scope or an identified test plan, the exact target is identified, and the preflight is approved.
- Stop for clarification when board, probe/adapter serial, port, storage device, address, payload, voltage/current limit, reset effect, artifact, or recovery path is ambiguous.
- Do not turn a detection result into permission to flash, reset, transmit, attach a debugger, or enable an output.

## Preflight

1. Record board identity, probe/adapter serial, power state, tool version, artifact checksum or exact stimulus, and recovery plan.
2. Confirm the artifact matches the target. Require explicit load address/partition for raw binaries and explicit destination for storage images.
3. Preserve recoverability: back up calibration, identity, keys, partition tables, boot configuration, and user data when in the overwrite range.
4. Confirm power, voltage levels, grounds, isolation, reset/boot straps, interlocks, and emergency-stop expectations.
5. Apply explicit bounds for addresses, CAN IDs/payloads, Modbus writes, SCPI limits, timeouts, and retries. Capture passive evidence first.

## Never Guess

- Never infer a raw `.bin` address, block device, partition, slot, fuse/option-byte value, security key, reset safety, or instrument limit.
- Never disable readout/security protection or erase provisioning data merely to make flashing succeed.
- Never use force, mass erase, unlock/recover, destructive partitioning, or broad bus traffic until its effect and recovery path are explicit.

## Postflight

Verify the requested result, restore the requested run/safe state, turn instrument outputs off when required, preserve/redact sensitive evidence, and record the exact command plus result in the relevant contract.
