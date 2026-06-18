# Workflow Usage

Use as the coordinator when a task spans more than one embedded phase.

Combination order:

1. Detect the project with `shared/project_detect.py`.
2. Choose `build-cmake` or `build-idf`.
3. Choose `flash-openocd`, `flash-jlink`, or `flash-idf`.
4. Add `debug-gdb-openocd` or `debug-jlink` if target inspection is needed.
5. Add `serial-monitor` for runtime evidence.
6. Add bus/instrument skills for external validation.
7. Add `memory-analysis`, `rtos-debug`, or `static-analysis` for focused failure modes.

Aggregate all outputs into the release evidence contract.
