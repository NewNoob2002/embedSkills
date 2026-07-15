# Embedded Linux Debug Routing

Choose the least perturbing evidence source that can answer the question:

- Startup/service failure: service status, journal, environment, permissions, loader diagnostics, and dependency resolution.
- Crash: core dump plus exact build IDs, executable, libraries, sysroot, and sources.
- Hang: all thread stacks, blocked syscalls, locks, scheduler state, and watchdog context.
- Leak/exhaustion: `/proc`, limits, file descriptors, sockets, allocator evidence, and a target-compatible instrumented build when needed.
- Kernel fault: complete console/pstore crash text, `vmlinux`, modules, `System.map`, config, DTB, and build IDs.

Record whether observation changed timing or process state. Use `test-embedded-firmware` to make the reproducer durable.
