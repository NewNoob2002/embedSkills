# RTOS Debug Usage

Use when firmware uses FreeRTOS, ThreadX, Zephyr, CMSIS-RTOS, or similar kernels.

Combines best with:

- `debug-gdb-openocd` or `debug-jlink` for target inspection.
- `serial-monitor` for task and watchdog logs.
- `memory-analysis` for stack/heap pressure.
- `peripheral-driver` for ISR-to-task interactions.

Consumes debug/runtime evidence and emits a scheduler-focused diagnosis.
