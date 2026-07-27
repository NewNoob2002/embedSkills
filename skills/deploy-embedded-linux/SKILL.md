---
name: deploy-embedded-linux
description: Safely deploy and verify embedded Linux applications, packages, kernels, DTBs, root filesystems, update bundles, or full storage images using SSH/package managers, recovery environments, U-Boot, fastboot, DFU, bmaptool, vendor tools, or explicitly identified block devices. Use when installing target software, writing Linux images, updating boot partitions, testing A/B or OTA updates, rolling back, or diagnosing deployment and boot failures.
---

# Deploy Embedded Linux

Treat every destination, partition, boot slot, and rollback path as explicit data. Read `shared/safety.md` and create `safety_preflight` before execution.

Read [deployment routing](references/usage.md) before choosing an update or raw-media path.

## Applicable Scenarios

Use for application/package installation, kernel/DTB/rootfs updates, recovery flashing, full-media imaging, A/B updates, OTA bundles, rollback checks, and boot verification.

## Necessary Inputs

Require board identity, transport/tool, exact destination device or partition/slot, artifact manifest and checksums, partition layout, boot chain, power/recovery constraints, data-preservation requirements, rollback method, and boot acceptance criteria.

## Automatic Detection

Inspect image manifests, `.wic`, `.bmap`, update bundles, partition tables, U-Boot variables/scripts, fastboot/DFU layouts, mount state, device serials, current slot/version, boot logs, and prior build contract.

## Execution Steps

1. Identify the target by stable serial/path and re-check capacity, model, partition table, mount state, current version/slot, and power.
2. Match every artifact checksum to a manifest and every artifact to an explicit partition, slot, filesystem path, or address.
3. Back up unique device data and boot metadata when they are in the operation's overwrite range.
4. Select the least destructive supported deployment path; prefer an authenticated update mechanism with rollback over raw media writes.
5. Quiesce services/filesystems, deploy, flush writes, and verify content or update status.
6. Boot the intended slot/configuration and capture console/service health evidence.
7. Exercise rollback or preserve a recovery path when required; record the final active slot/version.

## Failure Offloading

Hand artifact construction to `embedded-linux-development`, boot/runtime diagnosis to `debug-embedded-linux`, application tests to `test-embedded-firmware`, and hardware/power evidence to `visa-debug`.

## Platform Specifications

Commands and device naming differ across Linux, Windows, macOS, recovery shells, fastboot, DFU, and vendor tools. Raw disk images and sparse/bmap images are not interchangeable. Secure/measured boot, signed updates, dm-verity, encryption, and A/B metadata require the product's exact tooling and keys.

## Output Conventions

Emit one `deployment_result` per artifact/destination pair from `shared/contracts.md`, plus board identity, previous/final version or slot, verification result, boot evidence, rollback status, and logs.

## Handover Relationships

Pass boot/runtime failures to `debug-embedded-linux`, health checks to `test-embedded-firmware`, and resulting release evidence to `workflow`.

## Non-Negotiable Guardrails

- Never guess a block device, partition, slot, offset, filesystem, or destructive flag.
- Never write a mounted destination or the host system disk. Re-enumerate the target immediately before a raw write because device names can change.
- Never overwrite calibration, identity, keys, bootloader, environment, or user data unless each region is explicitly in scope and backed up when recoverable.
- Never disable signature verification or secure boot merely to make an image boot.
- Do not present `dd`, force, erase-all, or partition-table commands as generic copy/paste defaults; derive exact commands only after target verification.
