# Workflow Usage

Use as the coordinator when a task spans more than one embedded phase.

Combination order:

1. Detect the project with `shared/project_detect.py`.
2. Add `code-review-c-cpp` for semantic review and choose `build-cmake`, `build-idf`, or `embedded-linux-development`.
3. Choose `flash-openocd`, `flash-jlink`, `flash-idf`, or `deploy-embedded-linux`.
4. Add `debug-gdb-openocd`, `debug-jlink`, or `debug-embedded-linux` if target inspection is needed.
5. Add `serial-monitor` for runtime evidence.
6. Add bus/instrument skills for external validation.
7. Add `memory-analysis`, `rtos-debug`, or `static-analysis` for focused failure modes.
8. Add `test-embedded-firmware` for host, target, integration, or HIL verification.

Aggregate all outputs into the release evidence contract.
