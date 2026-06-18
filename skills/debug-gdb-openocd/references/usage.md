# Debug GDB OpenOCD Usage

Use after OpenOCD flashing or when investigating a target fault.

Combines best with:

- `flash-openocd` for matching programmed artifacts.
- `memory-analysis` for PC/LR/map correlation.
- `rtos-debug` for scheduler-aware failures.
- `serial-monitor` to correlate logs with breakpoints.

Consumes build and deployment evidence and emits the debug session contract.
