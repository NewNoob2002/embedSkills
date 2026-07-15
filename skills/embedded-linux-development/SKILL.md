---
name: embedded-linux-development
description: Develop and build embedded Linux software and images using cross-toolchains, sysroots, CMake, Meson, Make, Yocto/OpenEmbedded, Buildroot, kernel modules, device trees, bootloader integration, packages, and system services. Use when changing embedded Linux C/C++ applications, BSPs, kernel/device-tree configuration, root filesystems, recipes, packages, or reproducible target images; hand device deployment and live debugging to their focused skills.
---

# Embedded Linux Development

Build target-compatible software and image artifacts without contaminating the host or target sysroot.

Read [build-system routing](references/usage.md) before choosing the owning Yocto, Buildroot, kernel, or application layer.

## Applicable Scenarios

Use for embedded Linux applications, services, libraries, kernel modules, device trees, BSP layers, Yocto recipes, Buildroot packages, and image customization.

## Necessary Inputs

Require target board/SoC, CPU architecture and ABI, build system, toolchain/sysroot or SDK, distro/image configuration, kernel and bootloader versions, deployment interface, and acceptance criteria.

## Automatic Detection

Look for Yocto `conf`, `.bb`, `.bbappend`, layer files, Buildroot configs, kernel trees, `Kconfig`, device trees, cross files, SDK environment scripts, target triplets, service units, and image manifests. Run `shared/project_detect.py` at the project root.

## Execution Steps

1. Identify the authoritative build entry point and supported host environment.
2. Activate the exact SDK/toolchain and record compiler, target triplet, sysroot, libc, kernel headers, and build revision.
3. Preserve project configuration; make recipe, defconfig, device-tree, package, or source changes in the owning layer.
4. Build the smallest affected target before rebuilding a full image.
5. Validate dynamic dependencies, interpreter, RPATH/RUNPATH, ABI, kernel-module vermagic, DTB compatibility, service ownership/permissions, and reproducibility metadata.
6. Run host and target-appropriate tests.
7. Emit checksummed application/package/kernel/DTB/rootfs/image artifacts and a manifest.

## Failure Offloading

Hand semantic C/C++ review to `code-review-c-cpp`, live target diagnosis to `debug-embedded-linux`, image/media writing to `deploy-embedded-linux`, generic analyzers to `static-analysis`, and tests/HIL to `test-embedded-firmware`.

## Platform Specifications

Do not mix host and target headers or libraries. Respect the target ABI, libc, kernel UAPI, endianness, page size, filesystem layout, init system, capabilities/LSM policy, read-only rootfs, and reproducible-build constraints.

## Output Conventions

Emit `build_output` from `shared/contracts.md` with toolchain/sysroot identity, kernel/DTBs/modules, rootfs or update bundle, manifest, source revisions, licenses/SBOM when produced, and checksums.

## Handover Relationships

Pass artifacts and manifests to `deploy-embedded-linux`, symbols/sysroot to `debug-embedded-linux`, findings to `code-review-c-cpp`, and tests to `test-embedded-firmware`.

## Guardrails

- Do not edit generated work directories when a recipe, layer, defconfig, fragment, or source patch owns the change.
- Do not run `menuconfig` or equivalent as an undocumented source of truth; save intentional fragments/defconfigs.
- Do not copy random host libraries into the image to satisfy missing dependencies.
- Treat device-tree bindings, kernel config dependencies, module signing, secure boot, and update compatibility as versioned interfaces.
