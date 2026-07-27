---
name: debug-embedded-linux
description: Diagnose embedded Linux user-space and kernel failures using matching symbols and sysroots, gdb/gdbserver, core dumps, coredumpctl, strace, ltrace, sanitizers, perf, ftrace, dynamic-loader diagnostics, kernel logs, and crash dumps. Use for target crashes, hangs, leaks, startup failures, syscall or service problems, kernel oops/panics, module faults, or remote C/C++ debugging on embedded Linux.
---

# Debug Embedded Linux

Correlate target evidence with the exact deployed executable, libraries, kernel, modules, symbols, and source revision.

Read [debug routing](references/usage.md) when choosing the least perturbing evidence source.

## Applicable Scenarios

Use for user-space crashes/hangs, service failures, loader/ABI problems, resource leaks, performance faults, kernel oops/panics, and remote debugging.

## Necessary Inputs

Require target access, symptom/reproduction, architecture/ABI, deployed artifact identity, matching unstripped symbols, sysroot/rootfs manifest, kernel/module build IDs when relevant, and constraints on process interruption.

Read `shared/safety.md` and create `safety_preflight` before attaching a debugger, restarting a service, changing trace settings, or otherwise perturbing a target that cannot tolerate it.

## Automatic Detection

Inspect build IDs, core dumps, journal/syslog/dmesg, service status, `/proc`, executable/interpreter/library metadata, kernel config, modules, debug packages, and prior build/deployment contracts.

## Execution Steps

1. Capture time, uptime, process/service state, logs, resource limits, mounts, memory/disk pressure, and exact binary build IDs before restarting anything.
2. Reproduce with the least invasive observer: logs and `/proc`, then `strace`, profiling/tracing, core analysis, or an attached debugger as appropriate.
3. Load the exact executable, shared-library symbols, sysroot, sources, kernel image, and modules.
4. Account for ASLR, PIE, split debug info, optimized/inlined code, threads, signals, and partial/corrupt cores.
5. For hangs, capture all thread stacks and blocked syscalls; for crashes, capture signal, registers, stack, mappings, and relevant memory.
6. For kernel faults, preserve full oops/panic text and decode against matching `vmlinux`, modules, config, and map.
7. Verify the smallest fix with a reproducible test and unchanged diagnostic conditions.

## Failure Offloading

Hand source/build/sysroot mismatches to `embedded-linux-development`, semantic code defects to `code-review-c-cpp`, image rollback/deployment to `deploy-embedded-linux`, and automated verification to `test-embedded-firmware`.

## Platform Specifications

Use a debugger compatible with the target architecture and protocol. Prefer build IDs over filenames. Sanitizers generally require instrumented target-compatible builds and runtime libraries; do not assume host sanitizer results reproduce target ABI or timing.

## Output Conventions

Emit `debug_session` from `shared/contracts.md` with target identity, deployed build IDs, symbol/sysroot paths, transcript, stacks/registers, core or trace paths, diagnosis, and reproduction/verification commands.

## Handover Relationships

Pass confirmed fixes to `embedded-linux-development`, review evidence to `code-review-c-cpp`, tests to `test-embedded-firmware`, and deployment artifacts to `deploy-embedded-linux`.

## Guardrails

- Do not restart a failing service or delete logs/cores before preserving volatile evidence.
- Do not attach GDB, enable verbose tracing, or run stress tools when the requested scope cannot tolerate pauses or timing perturbation.
- Do not copy target secrets, credentials, or unrestricted memory dumps into artifacts; minimize and redact sensitive data.
- Treat a backtrace from mismatched symbols as invalid evidence.
