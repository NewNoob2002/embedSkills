# Embedded Test Routing

Select the lowest level that can falsify the requirement without losing the behavior under test:

- Host unit: algorithms, parsers, state machines, serialization, range/error handling.
- Target unit: compiler/ABI behavior, target libraries, low-level integration, timing-independent HAL boundaries.
- Integration/simulator: component contracts, services, filesystems, network/protocol flows.
- HIL: real peripherals, clocks, interrupts, DMA/cache, electrical behavior, buses, boot/update, and timing.

Use `shared/safety.md` for hardware stimulus. Preserve raw evidence and classify failures before retrying. Pair tests with `code-review-c-cpp`; neither replaces the other.
