# C/C++ Review Routing

Read this reference when selecting review depth.

- For a small patch, review changed functions, their direct dependencies, interfaces, and tests.
- For drivers and ISRs, include register semantics, DMA/cache rules, interrupt priorities, timeouts, and shared state.
- For embedded Linux code, include syscalls, partial I/O, signals, file descriptor lifetime, permissions, and service shutdown.
- For public headers or libraries, include API/ABI compatibility and all supported language modes.
- For safety/security-sensitive code, map each finding to an invariant, requirement, or concrete input/state transition.

Combine with `static-analysis` for configured tools and `test-embedded-firmware` for reproducible verification. Emit `review_result`; do not replace evidence with a generic checklist.
