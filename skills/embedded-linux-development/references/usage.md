# Embedded Linux Routing

Select the owning configuration layer before editing:

- Yocto/OpenEmbedded: prefer recipes, append files, distro/machine configuration, and patches in the correct layer; use the matching SDK or build environment.
- Buildroot: prefer package definitions, board overlays, defconfigs, and patches; keep output/build trees generated.
- Kernel/BSP: keep config fragments, device trees, bindings, and patches aligned with the exact kernel and board revision.
- Target applications: build against the exported sysroot/cross file and verify interpreter plus shared-library resolution for the target.

Read `shared/safety.md` before handing artifacts to deployment. Preserve the manifest and matching unstripped symbols for debugging.
